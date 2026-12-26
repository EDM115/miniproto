package main

import (
	"bufio"
	"encoding/binary"
	"fmt"
	"io"
	"os"
	"time"

	"github.com/gotd/td/bin"
	"github.com/gotd/td/tg"
)

func check(ok bool) {
	if !ok {
		panic("unexpected stream contents")
	}
}
func verify(m tg.MessageClass, want int) {
	msg := m.(*tg.Message)
	check(msg.ID == want && msg.PeerID.(*tg.PeerUser).UserID == 5000 && len(msg.Entities) == 2 && msg.Message == fmt.Sprintf("Hello 👋 %08d", want))
}
func main() {
	pause, err := time.ParseDuration(os.Args[1] + "ms")
	if err != nil {
		panic(err)
	}
	peers := make(map[int64]int64, 10000)
	for i := int64(1); i <= 10000; i++ {
		peers[i] = i + 100
	}
	peers[5000] = 123456
	checkUsers := func(users []tg.UserClass) {
		owner := users[0].(*tg.User)
		check(owner.ID == 5000 && owner.AccessHash == peers[5000])
	}
	reader := bufio.NewReader(os.Stdin)
	page, last := 50, 1
	fmt.Println(0)
	for {
		var length uint32
		if err := binary.Read(reader, binary.LittleEndian, &length); err == io.EOF {
			return
		} else if err != nil {
			panic(err)
		}
		check(length <= 1<<20)
		raw := make([]byte, length)
		if _, err := io.ReadFull(reader, raw); err != nil {
			panic(err)
		}
		buf := &bin.Buffer{Buf: raw}
		if binary.LittleEndian.Uint32(raw) == tg.UpdatesTypeID {
			var msg tg.Updates
			if err := msg.Decode(buf); err != nil {
				panic(err)
			}
			checkUsers(msg.Users)
			check(len(msg.Updates) == 10)
			for _, u := range msg.Updates {
				last++
				update := u.(*tg.UpdateNewMessage)
				check(update.Pts == last)
				verify(update.Message, last)
			}
			if pause > 0 {
				time.Sleep(pause)
			}
			fmt.Println(last)
		} else {
			var msg tg.MessagesMessages
			if err := msg.Decode(buf); err != nil {
				panic(err)
			}
			checkUsers(msg.Users)
			check(len(msg.Messages) == 50)
			for i, m := range msg.Messages {
				verify(m, page-i)
			}
			fmt.Println(-page)
			page = 150 - page
		}
		check(len(buf.Buf) == 0)
	}
}
