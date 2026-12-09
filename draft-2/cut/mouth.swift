// mouth: per-frame lip opening for every face, using Apple's Vision framework (built into macOS).
// Build: swiftc -O draft-2/cut/mouth.swift -o draft-2/cut/mouth
// Use:   draft-2/cut/mouth FRAME_DIR   -> one JSON line per frame: [[cx, cy, faceHeight, opening], ...]
// opening = inner-lip gap divided by face height, so it is comparable across shot sizes.
import Foundation
import Vision
import AppKit

let dir = URL(fileURLWithPath: CommandLine.arguments[1])
let files = try FileManager.default.contentsOfDirectory(at: dir, includingPropertiesForKeys: nil)
    .filter { $0.pathExtension == "jpg" }
    .sorted { $0.lastPathComponent < $1.lastPathComponent }

for file in files {
    var faces: [[Double]] = []
    if let image = NSImage(contentsOf: file),
       let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil) {
        let request = VNDetectFaceLandmarksRequest()
        try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([request])
        for face in request.results ?? [] {
            let box = face.boundingBox
            var opening = 0.0
            if let inner = face.landmarks?.innerLips, inner.pointCount > 2 {
                let ys = inner.normalizedPoints.map { Double($0.y) }
                opening = (ys.max()! - ys.min()!)   // already relative to the face box
            }
            faces.append([Double(box.midX), Double(box.midY), Double(box.height), opening])
        }
    }
    let data = try JSONSerialization.data(withJSONObject: faces)
    print(String(data: data, encoding: .utf8)!)
}
