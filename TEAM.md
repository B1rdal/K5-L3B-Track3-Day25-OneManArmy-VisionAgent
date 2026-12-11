# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** One Man Army
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/B1rdal/K5-L3L4-Track3-Day25-Vision-Agent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | ĐÀO ĐỨC SƠN | 2A202604105 | Implementation, evaluation and reporting lead | Full lab implementation and evaluation, including dataset, pipeline, experiment runs and report, with AI assistance. |

# Cá nhân

## DaoDucSon-2A202604105

- Vai trò: Phụ trách toàn bộ phần triển khai, đánh giá và báo cáo.
- Phần đã làm: Chuẩn bị và gán nhãn bộ 13 ảnh, triển khai pipeline, chạy probe, sweep, main và stress trên Colab, tạo overlay và viết báo cáo.
- Điều đã hiểu được: Một quyết định đúng vẫn có thể đi kèm vùng bằng chứng sai. Cần đo riêng độ chính xác quyết định và IoU của vùng bằng chứng.
- Khó khăn và cách xử lý: Chạy probe để xác định quy ước tọa độ 0–1000 theo thứ tự xyxy. Khi mô hình khoanh vùng hóa đơn quá rộng, điều chỉnh prompt và đo lại trên cùng bộ ảnh.
