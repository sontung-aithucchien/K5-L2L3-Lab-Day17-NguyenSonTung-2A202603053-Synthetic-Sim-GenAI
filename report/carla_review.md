# Report review lô ảnh CARLA

Kịch bản lô là S-01 trong [SCENARIO.md](../SCENARIO.md). Mỗi nhận xét dưới đây đối chiếu ảnh RGB với overlay nhãn tương ứng.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt chắn ngang phần lớn mặt đường, một người đi bộ đã ở trước xe. Ánh sáng tối, mặt đường hơi phản sáng nhưng không thấy hạt mưa hay mưa đang rơi.
- Nhận xét nhãn: Box bus ôm thân xe, box person bao trọn người; các xe/người khuất hoàn toàn không có box là hợp lý. Người còn rõ, chưa phải ca khuất sau bus.
- Cần cải thiện kịch bản: Bật mưa 42 và wetness đủ nhìn thấy; lấy thêm frame người vừa ló khỏi đầu xe buýt.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Bus nằm ngang đường và chiếm phần lớn khung; người ở phía phải xe. Cảnh tối, mặt đường phản sáng nhẹ nhưng không có dấu mưa rõ.
- Nhận xét nhãn: Box bus/person khớp vùng nhìn thấy; nhiều instance bị che có bbox null nên không phải box bị bỏ sót. Người không bị che đáng kể.
- Cần cải thiện kịch bản: Giữ bố cục che tầm nhìn nhưng thêm mưa trên kính/mặt đường và một người bị che một phần.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Bus chắn ngang ở giao lộ, người đang đi qua trước thân xe; đèn đường sáng trên nền trời tối, mặt đường khô.
- Nhận xét nhãn: Box person nhỏ hơn bus nhưng vẫn bao đủ người; box bus sát thân xe. Không thấy xe con trong ảnh nên không cần box car nhìn thấy.
- Cần cải thiện kịch bản: Thêm phản xạ nước và hạt mưa; thay đổi vị trí người qua nhiều frame từ sau bus đến giữa làn.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây ở tiền cảnh che một phần khu vực xe buýt; người đi bộ đứng sát bánh sau, có xe con ở xa bên phải. Bối cảnh tối và khô.
- Nhận xét nhãn: Box bus và person ôm vật thể; box car nhỏ ở xa cần rà kỹ nhưng hiện còn thấy xe. Người không bị cây che phần lớn.
- Cần cải thiện kịch bản: Tạo vị trí người thực sự bị thân bus che rồi mới bước ra; thêm mưa và phản quang ướt thay vì chỉ ánh đèn đêm.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Bus chắn ngang phố, người ở giữa đường; có xe đỏ phía sau bên phải và bồn cây sát vỉa hè.
- Nhận xét nhãn: Box bus/person/car theo sát phần nhìn thấy; xe con ở xa vẫn được giữ nhãn. Người hiện rõ toàn thân, chưa thể hiện tình huống bất ngờ.
- Cần cải thiện kịch bản: Đặt bus cách xe 10-12 m, cho người khuất sau đầu xe và bổ sung mưa/mặt đường ướt.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Phố đô thị có nhà và vỉa hè, bus chắn ngang và người ở phía trước; ánh sáng đêm khá đều, không có mưa nhìn thấy.
- Nhận xét nhãn: Box bus và person rõ, đúng vùng nhìn thấy; nền không có đối tượng car rõ để bổ sung. Đây là ca dễ nhìn hơn ca nguy hiểm.
- Cần cải thiện kịch bản: Chuyển khỏi bãi đỗ sang đường công cộng, giảm sáng đèn nền và thêm chuỗi người đi bộ xuất hiện sau vật cản.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Bus nằm ngang khung với người đi bộ trước thân xe; bối cảnh phố tối, có ánh phản chiếu nhẹ nhưng không đủ chứng minh mưa.
- Nhận xét nhãn: Box người và bus đều gọn; người có kích thước đủ học. Nhãn xe khuất không tạo box giả.
- Cần cải thiện kịch bản: Ghi nhận mưa bằng giọt trên kính, spray/bụi nước và vũng nước; tăng biến thiên khoảng cách người-bus.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Bus chắn gần hết đường, người ở bên trái thân xe và xe con nhỏ phía sau; khung tối nhưng đường khô, xe buýt mang chữ CARLA.
- Nhận xét nhãn: Box bus/person/car bao phần nhìn thấy, không thấy lỗi vượt biên; xe con nhỏ nên được rà ở độ phân giải gốc.
- Cần cải thiện kịch bản: Dùng asset bus không có chữ mô phỏng lộ rõ, thêm rain/wetness và tạo frame người còn bị bus che một phần.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Bus lớn ở giữa phố, người đi bộ phía trước; tường cao và đèn đường làm cảnh tối, không thấy mưa hoặc nước đọng.
- Nhận xét nhãn: Box người/bus tương ứng silhouette rõ; chưa có xe con nhìn thấy trong khung. Người khá lớn nên hữu ích cho baseline nhưng thiếu ca vật thể nhỏ.
- Cần cải thiện kịch bản: Thêm người ở xa/nhỏ và xe con trong làn; tạo mưa nhìn thấy thay vì chỉ đặt cảnh vào ban đêm.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Bus chắn ngang ở khu phố có cây và nhà thấp, người đi bộ bước qua phía trước; mặt đường sáng nhưng không có vệt nước rõ.
- Nhận xét nhãn: Box bus và person sát hình; các instance bị khuất có bbox null. Không có xe con hiện rõ để gán thêm.
- Cần cải thiện kịch bản: Thêm xe chạy tự do đúng mật độ S-01 và các frame liên tiếp người tiến từ sau bus ra làn xe.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Bus ở giữa phố, người đi bộ gần giữa khung; bối cảnh có cây và tường thấp. Trời tối, đường khô.
- Nhận xét nhãn: Box người và bus sát vật; người rõ và visibility 1.0, chưa có occlusion khó. Không thấy car nổi bật.
- Cần cải thiện kịch bản: Không để bus quá sát/cắt khung trong mọi mẫu; bổ sung khoảng cách 10-12 m và mưa nhìn thấy trên mặt đường.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Bus chiếm gần trọn chiều ngang và bị cắt bên trái; người sát bánh sau, xung quanh là phố nhiều nhà. Trời tối, đường khô.
- Nhận xét nhãn: Box người và bus bám sát vật; người rõ toàn thân, chưa có ca bị che. Không thấy car nổi bật.
- Cần cải thiện kịch bản: Bổ sung khoảng cách 10-12 m và mưa nhìn thấy; đặt người phía sau đầu bus trong một phần chuỗi frame.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Bus cách người đi bộ một khoảng, bức tường sáng sát bên phải tạo tương phản mạnh; cảnh đêm nhưng không thấy mưa hay mặt đường ướt.
- Nhận xét nhãn: Box person và bus sát silhouette; nhãn car có kích thước nhỏ/xa nên cần rà overlay ở độ phân giải gốc để chắc chắn khớp vật thể.
- Cần cải thiện kịch bản: Tách rõ ca sương mù khỏi ca mưa; với S-01 tăng rain/wetness và cho xe con ở nhiều khoảng cách.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Bus chắn ngang phố, một người băng qua phía trước và xe con đỏ ở xa bên phải; bối cảnh tối có đèn giao thông nhưng đường vẫn khô.
- Nhận xét nhãn: Box bus/person/car khớp các vật thể nhìn thấy; người đủ lớn và không bị che. Số xe nhìn thấy ít hơn mục tiêu mật độ tối đa.
- Cần cải thiện kịch bản: Tạo lưu lượng xe nền đa dạng, đồng thời giữ một xe con phía trước như yêu cầu; bổ sung hạt mưa và phản xạ.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Bus chắn ngang đường; có người chính gần đầu xe và một người áo xanh đứng trên vỉa hè bên phải.
- Nhận xét nhãn: Box bus và người chính đúng, nhưng overlay chỉ có một box person: người áo xanh nhìn thấy rõ bị thiếu nhãn. Đây là lỗi bỏ sót đối tượng cần sửa trong dữ liệu.
- Cần cải thiện kịch bản: Giữ cảnh có hai người nhưng tách rõ người băng qua và người đứng vỉa hè; rà nhãn cả hai instance trước khi dùng.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Bus gần như chắn ngang đường; người chính ở trước bánh trước và người thứ hai đứng bên phải cạnh vỉa hè, nền tối.
- Nhận xét nhãn: Cả hai box person và box bus đều hiện trên overlay, bao đủ đối tượng; người thứ hai không nên lọc vì kích thước còn đủ lớn.
- Cần cải thiện kịch bản: Tạo thêm trường hợp người thứ hai bị che sau bus và trẻ em/độ cao khác nhau; thêm mưa thay cho chỉ cảnh đêm.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Bus lớn chắn đường sát tường đá, người ở phía trái; cây và nhà tạo nền khác các khung phố mở nhưng không có mưa rõ.
- Nhận xét nhãn: Box người và bus phù hợp với phần nhìn thấy; người đủ rõ. Không có xe con nhìn thấy để gán.
- Cần cải thiện kịch bản: Thêm người khuất sau thân bus; kiểm tra rain 42 qua vệt mưa trên kính và mặt đường.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus lớn chắn giữa đường, người đi bộ gần trung tâm; ảnh mờ/tối hơn và có xe nhỏ ở xa, nhưng chưa có dấu hiệu mặt đường mưa.
- Nhận xét nhãn: Box person/bus ôm đối tượng; box car ở xa cần kiểm tra ngưỡng kích thước nhưng xe còn nhận ra được.
- Cần cải thiện kịch bản: Dành một nhóm riêng cho sương mù và giữ độ tương phản người-bus; S-01 cần mưa và puddle dễ nhận biết.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Bus chắn ngang ở giao lộ có nhà phố và đèn giao thông; người đi bộ phía trước, nền trời tối nhưng không thấy mưa.
- Nhận xét nhãn: Box person và bus đúng vùng; không có car thấy được. Silhouette người rõ nên đây là mẫu dễ, không đại diện người bị che.
- Cần cải thiện kịch bản: Loại cảnh gara khỏi S-01 hoặc ghi thành nhóm riêng; chuyển lại ra phố Town03 và bật mưa thực.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Bus chắn ngang dưới kết cấu bê tông, người đi bộ cạnh bánh trước; tường và vạch đường tạo nền đô thị, không thấy mưa.
- Nhận xét nhãn: Box bus/person khít; không thấy xe con. Người nhìn rõ toàn thân, cần thêm mẫu visibility thấp thay vì chỉ box đầy đủ.
- Cần cải thiện kịch bản: Đặt người sau đầu bus rồi lấy frame khi chỉ lộ một phần; duy trì mưa và phản chiếu nước xuyên chuỗi.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Bus án ngang ngã tư, người băng qua sát thân xe; có xe con ở bên trái. Cảnh đêm có đèn giao thông nhưng đường không ướt.
- Nhận xét nhãn: Box person/bus/car bám vật nhìn thấy; xe con ở xa vẫn có box. Chưa có người khuất hoặc trẻ em trong khung.
- Cần cải thiện kịch bản: Thêm người nhỏ tuổi và một xe con tiến gần; làm rõ mưa, nước bắn và độ lóa đèn theo điều kiện S-01.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Người đi bộ ở trước bus gần giữa đường; bus có cột lớn che một phần thân xe, khung tối và ánh đèn hầm gắt.
- Nhận xét nhãn: Box bus theo phần nhìn thấy, visibility 0.86 hợp lý với cột che; box person vẫn bám silhouette. Đây là ca che khuất hữu ích nhưng rất tối.
- Cần cải thiện kịch bản: Tăng sáng vùng người/camera vừa đủ và giữ occlusion có kiểm soát; ưu tiên mưa ngoài trời, không thay bằng gara.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Bus chắn ngang dưới kết cấu bê tông, người đi bộ ở trước thân xe; ánh sáng nhân tạo và đường khô.
- Nhận xét nhãn: Box bus/person khớp vật nhìn thấy; người và bus có tương phản đủ. Nền có cấu trúc khác nhưng bố cục bus chắn ngang vẫn lặp.
- Cần cải thiện kịch bản: Dịch bus về vị trí đỗ 10-12 m trên đường thường và đa dạng góc nhìn camera; thêm nước mưa trên kính.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bus và người ở dưới kết cấu hầm; một cột bê tông che khuất đáng kể, khung rất tối và khác bối cảnh phố ngoài trời.
- Nhận xét nhãn: Box bus theo phần nhìn thấy, visibility 0.66 hợp lý với cột che; box person bám silhouette nhưng cần rà mask ở vùng tối.
- Cần cải thiện kịch bản: Tăng sáng vùng người vừa đủ và giữ occlusion có kiểm soát; ưu tiên mưa ngoài trời thay vì gara.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Bus chắn vạch qua đường ở giao lộ; người đi bộ đứng trước xe, các tòa nhà và đèn giao thông phía sau.
- Nhận xét nhãn: Box bus/person ôm đủ hình; xe con không thấy rõ trong ảnh. Nên giữ làm biến thể giao lộ, không tính là đại diện mưa.
- Cần cải thiện kịch bản: Giữ một phần mẫu ở phố ngoài trời Town03, tăng số xe nền và sinh các thời điểm người từ sau bus bước ra.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Bus bị cột bê tông che một phần, người ở rìa xe và khó tách khỏi nền tối; visibility bus khoảng 0.80.
- Nhận xét nhãn: Mask/box bus thu theo vùng thấy được và box person đủ đầu-chân; giữ như ca che khuất nhưng rà lại ở kích thước gốc.
- Cần cải thiện kịch bản: Thêm ánh sáng/mưa để phân biệt người khỏi cột; tạo thêm mức che 25/50/75% thay vì chỉ cảnh rất tối.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Bus bị cột/tường che một phần, người ở gần đầu xe và khó tách khỏi nền tối; visibility bus khoảng 0.80.
- Nhận xét nhãn: Box bus chỉ bao phần nhìn thấy; box person hẹp (khoảng 29 px) nhưng còn đủ đầu-chân, nên giữ và rà ở kích thước gốc.
- Cần cải thiện kịch bản: Tăng sáng vừa phải, thêm mưa/wetness và tạo chuỗi trước-sau khi người bắt đầu ló ra từ điểm mù.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Bus chắn ngang phố; người chính đi sát đầu xe và một người khác đứng xa bên phải. Ánh sáng đêm, đường khô.
- Nhận xét nhãn: Hai người đều có box riêng, box người xa còn đủ lớn để giữ; box bus bám phần nhìn thấy. Không có car hiện rõ.
- Cần cải thiện kịch bản: Tạo tương tác người đi bộ với bus (đang bước từ sau xe) thay vì người đứng xa; thêm mưa nhìn thấy và xe con nền.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Bus gần sát tường bên phải và người đi bộ ở giữa thân xe; phố tối với vạch đường rõ, không thấy mưa.
- Nhận xét nhãn: Box person/bus khớp silhouette; người đủ lớn. Không có car nhìn thấy, trong khi các instance khuất hoàn toàn không cần box.
- Cần cải thiện kịch bản: Thay đổi hướng bus và vị trí người; tạo pha che khuất thực, thêm xe con và điều kiện mưa 42.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Xe buýt chắn gần hết nửa trái/giữa khung, người đi bộ đứng sát phía trước bánh sau bên phải. Có một xe con nhỏ ở góc dưới bên trái. Cảnh tối ban đêm nhưng mặt đường khô và không thấy hạt mưa hay vũng nước; bố cục phù hợp S-01 về bus ngang đường và người trước xe, chưa phù hợp phần điều kiện mưa.
- Nhận xét nhãn: Overlay có box bus che phần chính thân xe, box person sát người và box car rất nhỏ ở xa/cận foreground đều khớp phần nhìn thấy. Người và xe con đều còn đủ visibility; không thấy đối tượng điển hình bị bỏ nhãn trong khung.
- Cần cải thiện kịch bản: Giữ bố cục bus-ngang và xe con này làm baseline, nhưng bắt người từ sau đầu bus bước ra thành chuỗi frame liên tiếp và làm rõ rain/wetness; tăng độ sáng vừa đủ ở vùng người để giảm khả năng mất nhãn trong các ca tối.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: (1) Không thấy mưa hay mặt đường ướt dù S-01 yêu cầu mưa 42; (2) cùng một bus CARLA chắn ngang đường, người lớn đứng lộ rõ ở gần như mọi frame, ít thay đổi vị trí/động tác; (3) nền cảnh lặp lại và một số frame là gara/đường hầm thay vì phố Town03, xe con/giao thông nền thưa. Có ít nhất một lỗi thiếu nhãn người áo xanh ở 72f550e0.png.
- Tình huống còn thiếu: Người/trẻ em chỉ ló ra từ sau đầu bus, các mức che khuất khác nhau, xe con đang tiến tới, người ở xa/nhỏ, phản xạ mưa ban đêm rõ và bối cảnh đường phố đa dạng.
- Đề xuất kịch bản cho lần chạy sau: Xác nhận map Town03 và đo các điều kiện theo cấu hình; dùng seed khác để tạo nhiều bố cục, giữ bus cách camera 10-12 m, lấy chuỗi frame người từ khuất hoàn toàn đến băng qua, thêm xe con/xe nền theo mật độ; bật rain=42, cloud=66, fog=12 cùng wetness/puddles và lưu ảnh kiểm chứng. Rà overlay từng frame, đặc biệt mọi người đi bộ ngoài người chính.
