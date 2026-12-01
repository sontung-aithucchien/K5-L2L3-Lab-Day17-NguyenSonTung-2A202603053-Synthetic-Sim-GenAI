# Ảnh sinh bằng AI

## Nguồn và prompt

- Model: `segmind/tiny-sd`, checkpoint diffusion nhỏ chạy bằng Diffusers 0.43.0, DPMSolverMultistepScheduler, 10 bước, guidance 7.5, kích thước 512×512. Ảnh sinh ban đầu dùng fp16; 9 ảnh thay thế dùng CPU float32.
- Ảnh sinh ban đầu chạy CUDA trên NVIDIA RTX 3050 Laptop 4 GB; ảnh thay thế chạy CPU vì môi trường PyTorch hiện tại là bản CPU. Mỗi ảnh có seed/prompt riêng; record thiết bị được lưu tại [generation_record.json](../data/class_pack/genai/generation_record.json).
- Kích thước sinh thực tế là 512×512. Model Tiny-SD thuộc nguồn cộng đồng và nhanh hơn SD 1.5, nên chất lượng chi tiết có thể thấp hơn và cần rà kỹ.
- Tập mới gồm 25 ảnh, đủ 5 ảnh cho G1–G5:
  - G1 · Trẻ em xuất hiện từ sau xe buýt đang đỗ.
  - G2 · Đêm mưa, người băng qua đường và mặt đường phản chiếu.
  - G3 · Ngõ hẹp ban ngày, nhiều người và xe đỗ.
  - G4 · Sương mù hoặc ngược sáng với bus, xe và người.
  - G5 · Giờ tan tầm đông đúc với bus, xe con và người đi bộ.
- Negative prompt dùng cho cả lô: `watermark, text, logo, illustration, cartoon, extra limbs, distorted face, distorted hands, duplicate people, duplicate vehicles, blurry subject`.

## Số lượng và rà soát chất lượng

- Tập cuối có 25 ảnh; 9 ảnh G1/G2/G4 được sinh lại để bổ sung đối tượng nhìn thấy. Đã loại các ứng viên fallback dư khỏi thư mục làm việc.
- Phân bố: G1 5, G2 5, G3 5, G4 5, G5 5; đủ ngưỡng ít nhất 4 ảnh mỗi nhóm.
- Đã loại các ảnh fallback cũ `g1_06.png` đến `g1_08.png` khỏi thư mục làm việc để tránh trộn 640×384 và 512×512.
- Gán nhãn ban đầu bằng YOLO11n và sửa thủ công một số box bằng [giao diện gán nhãn](../out/label_ai.html). XML hiện có 25 ảnh, 74 box: 50 person, 12 car, 12 bus. Các box còn lại vẫn cần rà thủ công.
- Khung bắt được là gợi ý, chưa coi là nhãn cuối nếu box sai lớp, quá rộng, bỏ sót vật thể hoặc gán nhầm xe máy/khu vực nền.
- Với model Tiny-SD, lỗi thường gặp gồm bề mặt/biển số không đọc được, khuôn mặt tay méo, xe hoặc người biến dạng, và bối cảnh không nhất quán. Chỉ giữ ảnh rõ góc nhìn đường phố và loại các ảnh hỏng nặng trước nộp.
- Đã sinh lại 5 ảnh G1 với trẻ đeo ba lô; box person đã được tạo. Cần rà cuối bằng mắt để xác nhận tuổi/đường bao người do Tiny-SD đôi lúc tạo hình chưa tự nhiên. G4_04 có xe buýt trong sương và 3 box bus; ảnh không có người nhìn thấy.

## Nhận xét

- So với CARLA, ảnh AI bổ sung đủ nhóm G2–G5 nhưng thường thiếu nhất quán vật thể và chi tiết; CARLA có mask/instance ổn định hơn và toàn bộ lô đã được rà 30 ảnh.
- CARLA lặp bố cục bus ngang, ít mưa thật và có lỗi thiếu nhãn người ở `72f550e0.png`; AI cần bù nhóm đêm mưa, ngõ hẹp, sương mù và giờ cao điểm theo đúng 5 nhóm.
- Mọi box `person`, `car`, `bus` trong XML phải bám phần nhìn thấy và không gán xe máy hoặc xe đạp. Phương tiện dưới 20×20 px có thể bỏ qua theo hướng dẫn.
