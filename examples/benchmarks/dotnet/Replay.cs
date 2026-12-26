using TL;
public static class Replay
{
    static void Check(bool valid)
    {
        if (!valid) throw new InvalidDataException("Stream mismatch");
    }

    static void Verify(MessageBase item, int expected)
    {
        var msg = (Message)item;
        Check(msg.id == expected && msg.peer_id.ID == 5000 && msg.entities.Length == 2);
        Check(msg.message == $"Hello 👋 {expected:D8}");
    }

    public static void Run(int pause)
    {
        var peers = Enumerable.Range(1,10000).ToDictionary(id => (long)id, id => id + 100L);
        peers[5000] = 123456;
        using var reader = new BinaryReader(Console.OpenStandardInput());
        var last = 1;
        var page = 50;
        Console.WriteLine(0);
        while(true)
        {
            int length;
            try { length = reader.ReadInt32(); } catch(EndOfStreamException) { return; }
            Check(length is >0 and <=1048576);
            using var source = new MemoryStream(reader.ReadBytes(length), false);
            using var r = new BinaryReader(source);
            var obj = r.ReadTLObject();
            Check(source.Position == length);
            if (obj is Updates updates)
            {
                var sender = updates.users[5000];
                Check(sender.id==5000 && sender.access_hash==peers[5000]);
                Check(updates.updates.Length == 10);
                foreach(UpdateNewMessage update in updates.updates)
                {
                    Verify(update.message, ++last);
                    Check(update.pts == last);
                }
                if (pause>0) Thread.Sleep(pause);
                Console.WriteLine(last);
            }
            else
            {
                var reply = (Messages_Messages)obj;
                var sender = reply.users[5000];
                Check(sender.id==5000 && sender.access_hash==peers[5000]);
                Check(reply.messages.Length == 50);
                for (int i=0; i<50; i++) Verify(reply.messages[i],page-i);
                Console.WriteLine(-page);
                page=150-page;
            }
        }
    }
}
