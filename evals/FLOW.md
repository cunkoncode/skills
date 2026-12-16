# Quy trình làm lại một nhóm skill

Đã chạy xong với nhóm `core` ngày 2026-12-08. Làm lại đúng như vậy cho các nhóm còn lại.

## Đang ở đâu

- Xong: 4 skill `core-*`, commit `0bb125d` trên nhánh `core-skills`.
- Đã push `core-skills` và `mock-skills` (commit `9eabc33`, nằm trên `core-skills`) lên `cunkoncode/skills` ngày 2026-12-09, khi tài khoản `gh` đang active là `cunkoncode`. Chưa gộp vào `main`.
- Còn lại: 14 skill (`plan-*`, `implement-*`, `verify-*`, `show-me-*`, `setup`, `play`) vẫn còn khối `Reads / Writes / Done when / Stops` cũ.
- `design` và `mock`, 6 skill (thêm `design-coding-standard`; `design-codebase` đã đổi tên thành `design-component`): `mock-ui` và `mock-prototype` đã chốt, commit trên nhánh `mock-skills`. Bốn skill `design-*` còn chờ người dùng bấm Duyệt hoặc Không sửa cho hướng sửa vòng 1; `notes.json` chưa có nút nào của chúng. Subagent viết từng skill còn tiếp tục được bằng `SendMessage` trong phiên đã tạo chúng.
- `design-threat-modeling` đã chốt (Sonnet 3/3) và commit `90021a6` trên nhánh `threat-modeling-skill`, nằm trên `mock-skills`, đã push 2026-12-09, chưa gộp vào `main`. Ba skill `design-*` còn lại chưa chốt.
- `plan-big-request` và `plan-atdd`: viết lại ngày 2026-12-09 bằng subagent Opus có tra cứu (ID viết: `a95123723312f3c93` và `a83898837086e4874`), haiku vòng 1 đã chạy và ghi lên `findings.json`, đang chờ người dùng duyệt. Ba skill `design-*` (component, architecture, threat-modeling) đã sửa theo comment ngày 2026-12-09 nhưng chưa test lại; `design-coding-standard` chờ người dùng nói rõ comment bị cụt.
- Thứ tự đề xuất sau `plan`, người dùng chưa chốt: `implement` → `verify` → `show-me` → `setup` → `play`. `play` làm cuối vì nó gọi mọi skill khác.
- Chưa commit: 18 skill còn lại, việc xoá `skills/atdd`, `agents/`, `evals/`, `README.md`, `CLAUDE.md`, `.claude/`. `THIRD_PARTY_NOTICES.md` còn phần ghi công cho `design-*`.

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
- `play` còn nhắc "Stops for the user when" của các skill, và chạy `core-unslop-writing` thừa sau `core-technical-writing`.
- Trang goals còn các câu cần quyết cho nhóm chưa làm, ví dụ `show-me-your-work` theo nghĩa nào và `play` có đường sửa bug không.
- Chặn runner đọc ngoài thư mục làm việc cần cài `socat`. Chờ người dùng quyết.
