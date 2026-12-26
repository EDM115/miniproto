"""One interactive phone login with Telegram-managed challenges and explicit account creation."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from typing import TYPE_CHECKING, Literal

from miniproto.errors import AuthError, PasswordRequired, RpcError, SignUpRequired
from miniproto.raw import functions, types

if TYPE_CHECKING:
    from miniproto.auth.service import AuthService, Callback0

type LoginStage = Literal[
    "code", "email_setup", "email_code", "password", "sign_up", "payment", "complete", "cancelled"
]


class PhoneLogin:
    """An interactive authorization started by ``Client.begin_phone_login``.

    Inspect ``stage`` after each operation. A completed login exposes ``authorization`` and cannot be reused. Keep this object private and in memory. It holds a phone number and a short-lived challenge. Starting another login invalidates a previous challenge on the same client.

    Attributes:
        stage: Required next input or terminal status. States are code, email_setup, email_code, password, sign_up, payment, complete and cancelled.
        sent_code: Latest Telegram delivery details, including the next possible method and resend timeout.
        authorization: Completed authorization, or None until successful.
        terms_of_service: Terms returned by Telegram for a proposed new account.
        payment: Payment challenge returned for supported official clients. No purchase is made.
    """

    def __init__(
        self,
        service: AuthService,
        phone: str,
        *,
        active: Callable[[], bool] | None = None,
        on_complete: Callable[[object], Awaitable[None]] | None = None,
    ) -> None:
        """Bind one challenge to its account and lifecycle.

        Args:
            service: Authentication methods and storage for the current client.
            phone: International phone number including the country code.
            active: Optional check that this challenge still belongs to the current session.
            on_complete: Optional hook run after the authorization has been stored.
        """
        self._service = service
        self._phone = phone
        self._active = active
        self._on_complete = on_complete
        self._lock = asyncio.Lock()
        self.stage: LoginStage = "code"
        self.sent_code: types.AuthSentCode | None = None
        self.authorization: types.AuthAuthorization | None = None
        self.terms_of_service: object | None = None
        self.payment: types.AuthSentCodePaymentRequired | None = None

    def _check(self, *stages: LoginStage) -> None:
        """Reject a stale or out-of-order operation before it can affect the login.

        Args:
            stages: Permitted challenge states, or none for an account-only check.
        """
        if self._active is not None and not self._active():
            raise RuntimeError("this login was superseded or its client was disconnected")
        if stages and self.stage not in stages:
            raise RuntimeError(f"login is in the {self.stage} stage")

    def _code_hash(self) -> str:
        """Return the latest Telegram challenge hash"""
        sent = self.sent_code or self.payment
        if sent is None:
            raise RuntimeError("there is no active code challenge")
        return sent.phone_code_hash

    async def _send(self, request: object) -> object | None:
        """Handle two-factor challenges on both initial token reuse and later code checks.

        Args:
            request: One generated authentication or verification request.
        """
        self._check()
        try:
            result = await self._service._invoke_auth(request)
        except PasswordRequired:
            self._check()
            self.stage = "password"
            return None
        self._check()
        return result

    async def _accept(self, result: object) -> types.AuthAuthorization | None:
        """Advance the challenge or commit one successful account login.

        Args:
            result: Returned authorization, sent-code result or pending password challenge.
        """
        self._check()
        if result is None and self.stage == "password":
            return None
        if isinstance(result, types.AuthSentCode):
            self.sent_code = result
            self.payment = None
            self.stage = "email_setup" if isinstance(result.type, types.AuthSentCodeTypeSetUpEmailRequired) else "code"
            return None
        if isinstance(result, types.AuthSentCodePaymentRequired):
            self.sent_code = None
            self.payment = result
            self.stage = "payment"
            return None
        if isinstance(result, types.AuthSentCodeSuccess):
            result = result.authorization
        if isinstance(result, types.AuthAuthorizationSignUpRequired):
            self.stage = "sign_up"
            self.terms_of_service = result.terms_of_service
            return None
        if not isinstance(result, types.AuthAuthorization):
            raise RpcError("unexpected Telegram phone login response")
        await self._service._persist_authorization(result, phone=self._phone, is_bot=False)
        self.authorization = result
        self.stage = "complete"
        self._forget_challenge()
        if self._on_complete is not None:
            await self._on_complete(result)
        return result

    def _forget_challenge(self) -> None:
        """Release phone and challenge references after a terminal result"""
        self._phone = ""
        self.sent_code = None
        self.terms_of_service = None
        self.payment = None

    async def resend(self, *, reason: str | None = None) -> types.AuthAuthorization | None:
        """Request the next delivery method once Telegram's resend timeout has elapsed.

        Args:
            reason: Optional reason the previous delivery method could not be used.
        """
        async with self._lock:
            self._check("code", "email_setup", "email_code", "payment")
            result = await self._send(
                functions.AuthResendCode(phone_number=self._phone, phone_code_hash=self._code_hash(), reason=reason)
            )
            return await self._accept(result)

    async def cancel(self) -> None:
        """Cancel an outstanding code at Telegram and discard this local challenge"""
        async with self._lock:
            self._check("code", "email_setup", "email_code", "password", "sign_up", "payment")
            if self.sent_code is not None or self.payment is not None:
                await self._service._invoke_auth(
                    functions.AuthCancelCode(phone_number=self._phone, phone_code_hash=self._code_hash())
                )
            self.stage = "cancelled"
            self._forget_challenge()

    async def submit_code(self, code: str) -> types.AuthAuthorization | None:
        """Submit a login code and return the authorization or None if another stage is required.

        Args:
            code: Code from Telegram, the login email, SMS or call, including any leading zeroes.
        """
        async with self._lock:
            self._check("code")
            by_email = self.sent_code is not None and isinstance(self.sent_code.type, types.AuthSentCodeTypeEmailCode)
            request = functions.AuthSignIn(
                phone_number=self._phone,
                phone_code_hash=self._code_hash(),
                phone_code=None if by_email else code,
                email_verification=types.EmailVerificationCode(code=code) if by_email else None,
            )
            return await self._accept(await self._send(request))

    def _email_purpose(self) -> types.EmailVerifyPurposeLoginSetup:
        """Bind email verification to this login's phone and current challenge"""
        return types.EmailVerifyPurposeLoginSetup(phone_number=self._phone, phone_code_hash=self._code_hash())

    async def send_email_code(self, email: str) -> types.AccountSentEmailCode:
        """Ask Telegram to verify an email address for login.

        Args:
            email: Address where Telegram should send the setup verification code.
        """
        async with self._lock:
            self._check("email_setup", "email_code")
            sent = await self._service._invoke_auth(
                functions.AccountSendVerifyEmailCode(purpose=self._email_purpose(), email=email)
            )
            self._check()
            if not isinstance(sent, types.AccountSentEmailCode):
                raise RpcError("account.sendVerifyEmailCode returned an unexpected result")
            self.stage = "email_code"
            return sent

    async def verify_email(
        self, verification: str | types.EmailVerificationApple | types.EmailVerificationGoogle
    ) -> types.AuthAuthorization | None:
        """Verify the login email, then continue with the new stage returned by Telegram.

        Args:
            verification: Code sent to the setup email or an allowed Apple or Google verification token.
        """
        async with self._lock:
            self._check("email_setup", "email_code")
            if isinstance(verification, str):
                self._check("email_code")
                proof: object = types.EmailVerificationCode(code=verification)
            else:
                method = self.sent_code.type if self.sent_code is not None else None
                if isinstance(verification, types.EmailVerificationGoogle) and not getattr(
                    method, "google_signin_allowed", False
                ):
                    raise ValueError("Google verification was not offered")
                if isinstance(verification, types.EmailVerificationApple) and not getattr(
                    method, "apple_signin_allowed", False
                ):
                    raise ValueError("Apple verification was not offered")
                proof = verification
            result = await self._send(functions.AccountVerifyEmail(purpose=self._email_purpose(), verification=proof))
            if result is None and self.stage == "password":
                return None
            if not isinstance(result, types.AccountEmailVerifiedLogin):
                raise RpcError("account.verifyEmail did not return a login challenge")
            return await self._accept(result.sent_code)

    async def submit_password(self, password: str) -> types.AuthAuthorization:
        """Complete two-step verification with a fresh server challenge.

        Args:
            password: Telegram two-step verification password, never written to session storage.
        """
        async with self._lock:
            self._check("password")
            auth = await self._accept(await self._service._sign_in_password(lambda: password))
            if auth is None:
                raise RpcError("auth.checkPassword did not return an authorization")
            return auth

    async def sign_up(
        self, first_name: str, last_name: str = "", *, accept_terms: bool = False, no_joined_notifications: bool = False
    ) -> types.AuthAuthorization:
        """Create an account when Telegram explicitly requests registration.

        Args:
            first_name: New account's first name.
            last_name: Optional last name.
            accept_terms: Set only after the person has reviewed and accepted any returned terms.
            no_joined_notifications: Request that Telegram suppress notifications to contacts.
        """
        async with self._lock:
            self._check("sign_up")
            if self.terms_of_service is not None and not accept_terms:
                raise ValueError("the returned terms of service require consent before sign-up")
            request = functions.AuthSignUp(
                phone_number=self._phone,
                phone_code_hash=self._code_hash(),
                first_name=first_name,
                last_name=last_name,
                no_joined_notifications=no_joined_notifications,
            )
            auth = await self._accept(await self._send(request))
            if auth is None:
                raise RpcError("auth.signUp did not return an authorization")
            return auth

    async def _with_callbacks(
        self, code_callback: Callback0, password_callback: Callback0 | None
    ) -> types.AuthAuthorization:
        """Complete the callback-based subset of the staged API.

        Args:
            code_callback: Provider for the current verification code.
            password_callback: Optional provider for the two-step password.
        """
        from miniproto.auth.service import _resolve_callback

        if self.stage == "code":
            await self.submit_code(await _resolve_callback(code_callback))
        if self.stage == "password":
            if password_callback is None:
                raise PasswordRequired("account requires a 2FA password callback")
            return await self.submit_password(await _resolve_callback(password_callback))
        if self.stage == "sign_up":
            raise SignUpRequired("phone number requires sign-up before sign-in")
        if self.authorization is None:
            raise AuthError(f"login requires {self.stage}, use begin_phone_login() to handle this challenge")
        return self.authorization
