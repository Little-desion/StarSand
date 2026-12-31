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
run(37.6,43.35,0.5,0.145,"snow")
run(70.4,91.11,1.0,0.265,"roll")
run(91.09,109.94,1.0,0.25,"chips")
run(73.35,75.66,0.5,0.083,"liquid")
run(86.6,89.8,0.5,0.099,"cut")
run(93.32,96.66,0.5,0.093,"zoom")
run(101.2,107.58,0.5,0.18,"reveal")
