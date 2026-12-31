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
av.play()
let cue:[Double]=[0.03,0.4,0.8,1.09,1.36,1.5,1.65,1.8,2.03,2.36,2.6,2.85,3.1,3.4,3.77,4.08,4.26,4.45,4.67,4.95,5.18,5.42,5.62,5.88,6.13,6.4,6.7,7.04,7.35,7.7,8.12,8.43]
var j=0
start=Date()
while Date().timeIntervalSince(start)<13 {
 let now=av.currentTime().seconds
 if j<cue.count && now>=cue[j]{snap(String(format:"play%03d",j));j+=1}
 if now>8.49 && av.rate==0 {break}
 tick(0.009)
}
print("Reached",av.currentTime().seconds,"status",item.status.rawValue, "error",item.error as Any)
func seek(_ sec:Double){
 av.pause()
 var done=false
 av.seek(to:CMTime(seconds:sec,preferredTimescale:600),toleranceBefore:.zero,toleranceAfter:.zero,completionHandler:{ok in done=ok})
 let s=Date()
 while !done && Date().timeIntervalSince(s)<3 {tick(.init(0.03))}
 av.play()
 tick(0.47)
 snap("seek"+String(Int(10*sec)))
 av.pause()
}
seek(0.0)
seek(4.8)
seek(6.41)
seek(7.8)
