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
let cue:[Double]=[0.06,1.78,2.62,3.08,3.48,3.84,4.16,4.43,4.73,4.97,5.19,5.41,5.58,5.77,5.95,6.18,6.36,6.54,6.77,6.97,7.18,7.47,7.71,8.13,8.82,9.76,10.67,11.42,12.09,12.68,13.91,14.74,15.48,16.18,16.57,17.91,18.23,18.7,19.37,19.8,20.32,20.7,21.02,21.48,21.98,22.23,22.98,23.88,24.51,24.94,25.66,26.35,27.17,27.66,28.24,28.61,29.19,29.86,30.23,30.44,30.8,31.12,31.48,31.74,32.28,32.8,33.21,33.73,34.23,34.8,35.58,36.23,36.8,37.36,37.78,38.01,38.44,38.77,39.22,39.8,40.21,40.58,40.9,41.23,41.48,41.86,42.26,42.84,43.57,44.28,44.83,45.24,45.65,46.21,47.07,47.88,48.29,48.91,49.24,49.55,49.91,50.2,50.75,51.37,51.83,52.2,52.79,53.11,53.52,53.85,54.12,54.45,54.81,55.31,55.95,56.55,57.21,57.83,58.35,58.97,59.45,59.96,60.33,60.89,61.29,61.85,62.27,62.91,63.35,63.73,64.02,64.32,64.63,65.09,65.56,66.11,66.65,67.26,67.96,68.44,68.91,69.44,70.32,70.88,71.54,72.13,72.72,73.27,73.68,73.92]
var j=0
start=Date()
while Date().timeIntervalSince(start)<95 {
 let now=av.currentTime().seconds
 if j<cue.count && now>=cue[j]{snap("play"+String(j));j+=1}
 if now>73.95 && av.rate==0 {break}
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
seek(17.81)
seek(30.29)
seek(38.5)
seek(44.14)
seek(47.85)
seek(53.28)
seek(60.21)
seek(63.89)
seek(68.05)
seek(73.25)
seek(0.0)
print("Replay complete",item.error as Any)


