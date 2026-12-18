# Quy trình làm lại một nhóm skill

Đã chạy xong với nhóm `core` ngày 2026-12-08. Làm lại đúng như vậy cho các nhóm còn lại.

## Đang ở đâu (2026-12-18)

### Nhánh

Chưa nhánh nào gộp vào `main`. Mỗi nhánh nằm trên nhánh trước:

| Nhánh | Nội dung | Đã push |
|---|---|---|
| `core-skills` | 4 skill `core-*` (`0bb125d`) | 2026-12-09 |
| `mock-skills` | `mock-ui`, `mock-prototype` (`9eabc33`) | 2026-12-09 |
| `threat-modeling-skill` | `design-threat-modeling` (`90021a6`), các skill workflow và evals (`ba66298`), viết lại hai skill mock (đến `35dbc63`) | đến `90021a6` ngày 2026-12-09; bốn commit sau đi theo `skill-rework` |
| `skill-rework` | Mọi việc chưa commit tới 2026-12-18: bản viết lại của các nhóm `plan`, `design`, `implement`, `verify`, `show-me`, `setup`, `play`; đổi tên `implement-component-test` → `implement-test`, `show-me-your-work` → `show-me-proof`; xoá `implement-e2e-test`, `verify-code-quality`; thêm `core-test-behavior`; 16 câu tự giới hạn; agent `skill-writer` | 2026-12-18 |

`results.json` không commit, vì câu trả lời có thể chứa đường dẫn trên máy.

### Từng skill

| Skill | Trạng thái | Việc tiếp theo |
|---|---|---|
| `core-*` (4), `mock-ui`, `mock-prototype`, `design-threat-modeling` | Đã chốt, có trong `.claude-plugin/plugin.json` | Chạy lại eval khi tiện, vì 16 câu tự giới hạn đã sửa trong `core-interview`, `core-blast-radius`, `design-threat-modeling`, `mock-ui` |
| `plan-big-request` | Mục tiêu đổi ngày 2026-12-18 thành bản tổng quan cho người đọc: làm gì, tương lai, cần đổi gì và vì sao, các phần (rõ / còn quyết / chưa biết); cập nhật lại sau mỗi vòng review; không xếp lát, không chọn việc làm ngay, không tự từ chối việc nhỏ. Viết lại bằng agent `skill-writer`. Haiku vòng 2: 3/3 đạt (`rewrite`, `foggy`, `review-round`) | Chờ người dùng duyệt `r2p1` (phần Hiện nay không thành danh sách lỗi code) và `r2p2` ("Chắc chắn" chỉ gồm điều người dùng hoặc nguồn đã nói). Sau đó chạy Sonnet rồi chốt. Fixture `netctl` không còn case nào dùng |
| `plan-atdd` | Haiku vòng 1 đã ghi lên `findings.json` | Chờ người dùng duyệt |
| `design-component`, `design-architecture` | Sửa theo comment ngày 2026-12-09, chưa test lại | Chạy haiku |
| `design-coding-standard` | Haiku vòng 2 ngày 2026-12-17 | Chờ người dùng duyệt |
| `implement-*`, `verify-*`, `show-me-*`, `setup`, `play` | Đã bỏ khối `Reads / Writes / Done when / Stops`, chưa qua vòng duyệt nào | Thứ tự đề xuất, người dùng chưa chốt: `implement` → `verify` → `show-me` → `setup` → `play` |

### Đã quyết ngày 2026-12-18

- Skill không tự dừng vì việc nhỏ và không cấm việc người dùng yêu cầu. Người dùng duyệt sửa 16 câu kiểu này trong `core-interview`, `design-threat-modeling`, `implement-ci-flow`, `play`, `design-architecture`, `setup`, `core-blast-radius`, `review-code`, `verify-ci`, `plan-atdd`, `design-coding-standard`, `mock-ui`. Kết quả eval cũ của các skill đó đã cũ.
- Viết hoặc viết lại skill bằng agent `skill-writer` (`.claude/agents/skill-writer.md`).

## Trang để người dùng duyệt

Chạy `python3 evals/serve.py`, mở http://127.0.0.1:4180/goals. Trang eval thô ở `/`. Sửa `serve.py` thì phải khởi động lại server.

| File trong `evals/goals/` | Ai ghi | Nội dung |
|---|---|---|
| `goals.json` | Claude | Mục tiêu, "Đạt khi", tham khảo pstack và Matt, chỗ lệch, câu cần quyết |
| `findings.json` | Claude | Kết quả test và hướng sửa, theo từng skill |
| `notes.json` | Người dùng, qua trang | Nút đã bấm và comment. **Không ghi đè** |

## Các bước cho một nhóm

1. **Người dùng review mục tiêu** trên trang. Đọc `notes.json`, trả lời và phản biện. Chưa sửa file nào.
2. **Giao subagent Opus 5.5 viết**, mỗi skill một subagent mới (`general-purpose`, không dùng `fork`). Xem mẫu giao việc bên dưới.
3. **Kiểm bản viết.** Đúng phạm vi, không còn khối contract. Chép từ nguồn ngoài thì ghi công trong `THIRD_PARTY_NOTICES.md`.
4. **Test trên haiku.** Sửa phần `expected` của case theo mục tiêu mới nếu cần. Mỗi skill 3 case. Lượt chạy mới ghi đè `results.json`, nên chép bản cũ ra trước.
   `python3 evals/run.py run <skill> --model haiku --jobs 6`
5. **Chấm.** Đọc từng câu trả lời, so với bản không dùng skill, kiểm sự thật với fixture. Muốn biết runner có đọc một file hay không thì xem log `~/.claude/projects/-tmp-<project>-*/`.
6. **Ghi `findings.json`, rồi dừng chờ duyệt.** Không tự sửa skill.
7. **Sửa đúng mục được duyệt**, giao lại cho subagent đã viết skill đó (`SendMessage`). Nói rõ mục nào bị từ chối để nó đừng làm.
8. Lặp bước 4 đến 7.
9. **Chốt.** Chạy một lượt `--model sonnet` trước khi chốt, rồi người dùng bấm **Chốt**.
10. **Commit khi người dùng bảo.** Tạo nhánh riêng. Gồm thư mục skill, `THIRD_PARTY_NOTICES.md` và danh sách `skills` trong `.claude-plugin/plugin.json`. Không commit `results.json`, vì câu trả lời có thể chứa đường dẫn trên máy.

## Mẫu giao việc cho subagent viết

- File được sửa: chỉ thư mục của skill đó. Không commit, không chạy lệnh git làm đổi index.
- Không mở `evals/`, `local/archive/`, `.claude/`, để không viết skill theo đề test.
- Đọc `CLAUDE.md` **từ đĩa**. Bản nạp sẵn trong context có thể đã cũ.
- Đọc trang best practices, skill tương ứng của pstack và Matt, và file hiện tại.
- Đưa nguyên ý comment của người dùng, các thay đổi đã duyệt và các thay đổi bị từ chối. Mô tả vấn đề một cách tổng quát, không nhắc case test.
- Yêu cầu trả lời: file đã viết và các lựa chọn chính. Thứ gì thêm ngoài yêu cầu thì phải nói ra.

## Dạng `findings.json`

```json
{"<skill>": {"round": 1, "model": "haiku", "date": "2026-12-08", "summary": "…",
  "cases": [{"id": "<case id>", "title": "…", "state": "ok | issue", "note": "…"}],
  "proposals": [{"id": "r1p1", "problem": "…", "change": "…"},
                {"id": "close1", "kind": "close", "problem": "Chốt skill này?"}]}}
```

- Mỗi vòng tăng `round` và dùng `id` mới (`r2p1`, `close2`). Dùng lại `id` cũ thì nút người dùng đã bấm bị tính sang vòng mới.
- Ô comment của vòng 1 lưu ở `reply`, vòng N ở `reply<N>`. Trang chỉ hiện lại `comment`, `reply` và `reply2`.

## Người dùng muốn gì

- Theo [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Câu đọc một lần là hiểu, không nén thành cách ngôn.
- Không đặt giới hạn số dòng hay số chữ khi không thật cần.
- Giữ phần hữu ích của pstack và Matt. Skill dài hơn cũng được nếu đủ và hiệu quả.
- Viết trả lời bằng tiếng Việt, ngắn.

## Bài học khi test

- Haiku hay chép nhãn tiếng Anh trong mẫu vào câu trả lời, có lúc trả lời hẳn tiếng Anh.
- Bước nằm cuối file dễ bị bỏ. Bước "đọc file khác" nên đặt ở bước 1.
- Sonnet có một lượt nói "giờ tôi viết báo cáo" rồi dừng. Chạy lại case đó trước khi kết luận.
- Bên "không dùng skill" vẫn thấy plugin người dùng đã cài.
- Sửa `evals/run.py` hoặc skill `run-eval` làm mọi kết quả thành cũ.

## Người dùng đã từ chối, đừng đề xuất lại

| Skill | Hướng sửa bị từ chối |
|---|---|
| `core-interview` | Đổi nhãn mẫu thành chỗ trống; ghi rõ ngôn ngữ cho câu một dòng; cấm lấy đồ cài sẵn làm cơ sở |
| `core-blast-radius` | Đưa luật "thay đổi nhỏ" lên đầu; rút gọn bảng; giới hạn mục việc cần làm khi review; dịch tên mục |
| `core-technical-writing` | Sửa fixture `mr-body`; chỉ viết phần được yêu cầu; không đưa điểm yếu bảo mật vào tài liệu ngoài; ghi rõ ngôn ngữ trả lời |
| `core-unslop-writing` | Đưa kiểm tra đoạn sạch lên đầu; chỉ đổi câu khi chỉ ra được luật |
| `mock-ui` | Thu thanh chuyển phương án thành nút nhỏ; dựng màn hình trong khung thiết bị với điều khiển bên ngoài; ghi cứng nội dung câu trả lời |

## Việc để dành

- `mock-ui` tự chọn chỗ tiêu chí chưa nói và không đánh dấu trong mock, còn `implement-e2e-test` lấy chữ và màn hình từ mock. Xem lại khi làm nhóm `implement`.
- `play`: tóm tắt gate 2 chưa nhắc chữ ký hàm và chỗ gắn test mà `design-component` báo lại; đường "Small change" bỏ qua `design-component` dù các skill implement cần ghi chú module.
- `setup` bỏ qua file đã có. Nếu `design-coding-standard` chạy trước và tạo `standards.md`, `setup` sẽ không thêm các quy ước khác. Sửa khi làm `setup`.
- Mối đe doạ người dùng chọn "sửa" mà không thành abuse case chưa tới được code: `design-component` và `implement-tdd` không đọc danh sách đó. `verify-code-quality` cũng chưa bỏ qua mối đe doạ đã chấp nhận hoặc để sau. `play` chưa nhắc việc chọn ở gate 1. Xử lý khi làm nhóm `implement`, `verify`, `play`.
- `design-threat-modeling` (quyết định 2026-12-09): không sửa file acceptance có sẵn; abuse case của các mối đe doạ người dùng chọn sửa nằm cuối file threat model; sơ đồ vẽ bằng Mermaid; chạy trước khi code. Khi làm nhóm `implement`, `verify`, `play` và README: đọc abuse case từ file threat model thay vì từ acceptance.
- `play`: dòng "Foggy or large request" còn nói "New feature on the slice the user picks", mà `plan-big-request` (2026-12-18) không còn lát cắt. Sửa khi làm `play`.
- `play` còn nhắc "Stops for the user when" của các skill, và chạy `core-unslop-writing` thừa sau `core-technical-writing`.
- Trang goals còn các câu cần quyết cho nhóm chưa làm, ví dụ `show-me-your-work` theo nghĩa nào và `play` có đường sửa bug không.
- Chặn runner đọc ngoài thư mục làm việc cần cài `socat`. Chờ người dùng quyết.
