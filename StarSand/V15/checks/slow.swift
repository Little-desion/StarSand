import Foundation
import AVFoundation
import CoreImage
import CoreGraphics
let url = URL(fileURLWithPath: CommandLine.arguments[1])
let item = AVPlayerItem(url:url)
let taps = AVPlayerItemVideoOutput(pixelBufferAttributes:[kCVPixelBufferPixelFormatTypeKey as String:Int(kCVPixelFormatType_32BGRA)])
item.add(taps)
let av = AVPlayer(playerItem:item)
av.isMuted=true
av.actionAtItemEnd = .pause
let ci=CIContext(options: nil)
func tick(_ d:Double){RunLoop.current.run(until:Date(timeIntervalSinceNow:d))}
var start=Date()
while item.status == .unknown && Date().timeIntervalSince(start)<10 {tick(0.04)}
guard item.status == .readyToPlay else {fatalError(item.error?.localizedDescription ?? "AVPlayerItem loading")}
print("AVPlayerItem ready",item.duration.seconds)
func snap(_ key:String){
 let t=av.currentTime()
 if let frame=taps.copyPixelBuffer(forItemTime:t,itemTimeForDisplay:nil){
  let image=CIImage(cvPixelBuffer:frame)
  try? ci.writeJPEGRepresentation(of:image,to:URL(fileURLWithPath:"checks/"+key+".jpg"),colorSpace:CGColorSpaceCreateDeviceRGB(),options:[:])
  print(key,String(format:"%.3f",t.seconds),"rate",av.rate,"video",CVPixelBufferGetWidth(frame),CVPixelBufferGetHeight(frame))
 } else{print(key,"no pixel",t.seconds)}
 fflush(stdout)
}
func run(_ begin:Double,_ end:Double,_ speed:Float,_ step:Double,_ label:String) {
    av.pause()
    var ready=false
    av.seek(to:CMTime(seconds:begin,preferredTimescale:600),toleranceBefore:.zero,toleranceAfter:.zero,completionHandler:{ok in ready=ok})
    let initial=Date()
    while !ready && Date().timeIntervalSince(initial)<3{tick(0.02)}
    av.playImmediately(atRate:speed)
    var next=begin+0.016
    var n=0
    var previous=begin
    var largest=0.0
    while Date().timeIntervalSince(initial)<38 {
        let tm=av.currentTime().seconds
        if tm>=next {
            snap(label+String(format:"%03d",n))
            next+=step;n+=1
        }
        largest=max(largest,tm-previous)
        previous=tm
        if tm>=end {break}
        tick(0.006)
    }
    av.pause()
    print(label,"Ended",previous,"wall",Date().timeIntervalSince(initial),"max tick",largest,"error",item.error as Any)
    fflush(stdout)
}
run(11.1,27.1,1.0,0.25,"optic")
run(27.0,42.3,1.0,0.25,"peak")
run(47.8,60.4,1.0,0.25,"sand")
run(60.3,73.89,1.0,0.25,"melt")
run(39.25,41.9,0.5,0.09,"flake")
run(24.1,31.5,0.5,0.12,"cliff")
run(47.35,52.45,0.5,0.1,"veil")
run(63.5,67.8,0.5,0.1,"rim")
