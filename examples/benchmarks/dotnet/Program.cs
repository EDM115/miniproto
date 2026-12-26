using System.Diagnostics;
using TL;
using TL.Methods;
static double Run(int n,Func<object> op){
 for(int i=0;i<n/10;i++) GC.KeepAlive(op());
 var w=Stopwatch.StartNew();
 for(int i=0;i<n;i++) GC.KeepAlive(op());
 return w.Elapsed.TotalNanoseconds/n;
}
static TL.IObject Read(byte[] data){
 using var ms=new MemoryStream(data,false);
 using var r=new BinaryReader(ms);
 return r.ReadTLObject();
}
if (args.Length == 2 && args[0]=="--replay") { Replay.Run(int.Parse(args[1])); return; }
var query=new Messages_GetHistory{peer=new InputPeerChannel(123,456),offset_id=51,offset_date=DateTime.UnixEpoch,limit=100};
var part=new Upload_SaveFilePart{file_id=42,file_part=3,bytes=Enumerable.Repeat((byte)97,524288).ToArray()};
var h=new FileHash{limit=524288,hash=Enumerable.Repeat((byte)98,32).ToArray()}.ToBytes();
var c=new Upload_CdnFile{bytes=Enumerable.Repeat((byte)99,524288).ToArray()}.ToBytes();
if(args.Length>0){
 using var s=Console.OpenStandardOutput();
 foreach(var a in new byte[][]{query.ToBytes(),part.ToBytes(),Read(h).ToBytes(),Read(c).ToBytes()})s.Write(a);
 return;
}
Console.WriteLine(System.Text.Json.JsonSerializer.Serialize(new[]{Run(100000,()=>query.ToBytes()),Run(2048,()=>part.ToBytes()),Run(100000,()=>Read(h)),Run(2048,()=>Read(c))}));
