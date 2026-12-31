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
let cue:[Double]=[0.06,1.78,2.62,3.08,3.48,3.84,4.16,4.43,4.73,4.97,5.19,5.41,5.58,5.77,5.95,6.18,6.36,6.54,6.77,6.97,7.18,7.47,7.71,8.13,8.82,9.76,10.67,11.42,12.09,12.68,13.91,14.74,15.48,16.18,16.57,17.91,18.23,18.7,19.37,19.8,20.32,20.7,21.02,21.48,21.98,22.23,22.98,23.88,24.51,24.94,25.66,26.35,27.17,27.66,28.24,28.61,29.19,29.86,30.23,30.44,30.8,31.12,31.48,31.74,32.28,32.8,33.21,33.73,34.23,34.8,35.58,36.23,36.8,37.36,37.78,38.01,38.44,38.77,39.22,39.8,40.21,40.58,40.9,41.23,41.48,41.86,42.26,42.84,43.57,44.28,44.83,45.24,45.65,46.21,47.07,47.88,48.29,48.91,49.24,49.55,49.91,50.2,50.75,51.37,51.83,52.2,52.79,53.11,53.52,53.85,54.12,54.45,54.81,55.31,55.95,56.55,57.21,57.83,58.35,58.97,59.45,59.96,60.33,60.89,61.29,61.85,62.27,62.91,63.35,63.73,64.02,64.32,64.63,65.09,65.56,66.11,66.65,67.26,67.96,68.44,68.91,69.44,70.32,70.88,71.54,72.13,72.72,73.27,73.68,73.92,74.1,74.22,74.57,75.26,76.03,76.65,77.21,77.96,78.29,78.67,79.22,79.56,80.14,80.41,80.69,81.11,81.41,81.82,82.37,82.85,83.45,84.13,84.61,85.46,86.08,86.52,86.84,87.01,87.14,87.22,87.42,87.88,88.35,88.78,89.13,89.47,90.11,90.54,90.88,91.31,91.65,92.09,92.52,92.86,93.21,93.57,93.92,94.0,94.28,94.76,95.12,95.59,96.19,96.54,96.89,97.27,97.74,98.11,98.47,98.98,99.46,99.94,100.56,101.16,101.74,102.21,102.6,102.83,103.14,103.49,103.92,104.11,104.33,104.68,105.21,105.75,106.23,106.77,107.24,107.85,108.12,108.44,108.85,109.11,109.57,109.91,110.03,110.44,110.83,111.23,111.63,112.03,112.44,112.83,113.23,113.63,114.03,114.44,114.83,115.23,115.63,116.03,116.44,116.83,117.23,117.63,118.03,118.44,118.83,119.23,119.63,120.03,120.44,120.83,121.23,121.63,122.03,122.44,122.83,123.23,123.63,124.03,124.44,124.83,125.23,125.63,126.03,126.44,126.83,127.23,127.63,128.03,128.44,128.84,129.24,129.63,130.03,130.44,130.84,131.24,131.63,132.03,132.44,132.84,133.24,133.63,134.03,134.44,134.84,135.24,135.63,136.03,136.44,136.84,137.24,137.63,138.03,138.44,138.84,139.24,139.63,140.03,140.44,140.84,141.24,141.63,141.94,142.03,142.43,142.83,143.23,143.63,144.03,144.43,144.83,145.23,145.63,146.03,146.43,146.83,147.23,147.63,148.03,148.43,148.83,149.23,149.63,150.03,150.43,150.83,151.23,151.63,152.03,152.43,152.83,153.23,153.63,154.03,154.43,154.83,155.23,155.63,156.03,156.43,156.83,157.23,157.63,158.03,158.43,158.83,159.23,159.63,160.03,160.43,160.83,161.23,161.63,162.03,162.43,162.83,163.23,163.63,164.03,164.43,164.83,165.23,165.63,166.03,166.43,166.83,167.23,167.63,168.03,168.43,168.83,169.23,169.63,170.03,170.43,170.83,171.23,171.63,172.03,172.43,172.83,173.23,173.63,174.03,174.43,174.83,175.23,175.63,176.03,176.43,176.83,177.23,177.63,178.03,178.43,178.83,179.23,179.63,179.92]
var j=0
start=Date()
while Date().timeIntervalSince(start)<204 {
 let now=av.currentTime().seconds
 if j<cue.count && now>=cue[j]{snap("play"+String(j));j+=1}
 if now>179.96 && av.rate==0 {break}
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
seek(4.800)
seek(6.410)
seek(17.810)
seek(30.290)
seek(38.500)
seek(39.780)
seek(41.620)
seek(42.670)
seek(44.110)
seek(47.510)
seek(53.280)
seek(60.210)
seek(63.890)
seek(68.050)
seek(73.250)
seek(73.980)
seek(77.710)
seek(80.450)
seek(86.890)
seek(87.490)
seek(91.380)
seek(94.000)
seek(96.770)
seek(102.540)
seek(104.550)
seek(107.000)
seek(109.390)
seek(109.530)
seek(109.970)
seek(110.080)
seek(116.300)
seek(122.010)
seek(126.590)
seek(127.640)
seek(132.000)
seek(138.350)
seek(141.360)
seek(141.942)
seek(144.710)
seek(148.420)
seek(151.560)
seek(152.650)
seek(153.010)
seek(155.110)
seek(157.400)
seek(160.200)
seek(163.710)
seek(164.240)
seek(167.190)
seek(169.500)
seek(171.100)
seek(172.760)
seek(175.600)
seek(177.880)
seek(178.670)
seek(179.170)
seek(0.000)

print("Replay complete",item.error as Any)
