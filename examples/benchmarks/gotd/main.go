package main

import (
	"bytes"
	"fmt"
	"github.com/gotd/td/bin"
	"github.com/gotd/td/tg"
	"os"
	"time"
)

func enc(o bin.Encoder) []byte {
	b := bin.Buffer{}
	if e := o.Encode(&b); e != nil {
		panic(e)
	}
	return b.Raw()
}

var s []byte
var h *tg.FileHash
var c *tg.UploadCDNFile

func run(n int, f func()) float64 {
	for i := 0; i < n/10; i++ {
		f()
	}
	a := time.Now()
	for i := 0; i < n; i++ {
		f()
	}
	return float64(time.Since(a).Nanoseconds()) / float64(n)
}
func main() {
	hist := &tg.MessagesGetHistoryRequest{Peer: &tg.InputPeerChannel{ChannelID: 123, AccessHash: 456}, OffsetID: 51, Limit: 100}
	part := &tg.UploadSaveFilePartRequest{FileID: 42, FilePart: 3, Bytes: bytes.Repeat([]byte{97}, 524288)}
	hash := enc(&tg.FileHash{Limit: 524288, Hash: bytes.Repeat([]byte{98}, 32)})
	cdn := enc(&tg.UploadCDNFile{Bytes: bytes.Repeat([]byte{99}, 524288)})
	readh := func() {
		v := new(tg.FileHash)
		if e := v.Decode(&bin.Buffer{Buf: hash}); e != nil {
			panic(e)
		}
		h = v
	}
	readc := func() {
		v := new(tg.UploadCDNFile)
		if e := v.Decode(&bin.Buffer{Buf: cdn}); e != nil {
			panic(e)
		}
		c = v
	}
	if len(os.Args) > 1 {
		readh()
		readc()
		for _, b := range [][]byte{enc(hist), enc(part), enc(h), enc(c)} {
			os.Stdout.Write(b)
		}
		return
	}
	fmt.Printf("[%g,%g,%g,%g]\n", run(100000, func() { s = enc(hist) }), run(2048, func() { s = enc(part) }), run(100000, readh), run(2048, readc))
}
