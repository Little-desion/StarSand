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
let cue:[Double]=[0.05,1.75,2.37,3.5,4.06,5.76,6.68,7.46,8.39,9.82,10.8,11.87,12.83,13.77,14.75,15.42,16.77,17.91,18.64,19.74,20.45,21.33,22.87,23.52,24.83,25.52,26.28,27.65,28.71,29.9]
var j=0
start=Date()
while Date().timeIntervalSince(start)<39 {
 let now=av.currentTime().seconds
 if j<cue.count && now>=cue[j]{snap("play"+String(j));j+=1}
 if now>29.95 && av.rate==0 {break}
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
seek(15.0)
seek(21.0)
seek(29.25)
seek(0.0)
print("Replay complete",item.error as Any)
