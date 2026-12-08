---
name: core-unslop-writing
description: Removes the patterns that make text read as AI-written, and keeps its meaning and facts. Use when the user asks to clean up or humanize text, or before delivering a document.
disable-model-invocation: true
---

# Unslop

Scan the text for the patterns below, then rewrite the places that have them. Keep the meaning, every fact, name, number and code span, and the author's tone. Add no new claims. Do not translate. Leave quotes, legal wording and code as they are.

Some rules ask for a number, a source, an actor or a mechanism. Use only what the text or material you have read gives you. Never invent one.

## Words

- No AI vocabulary: additionally, crucial, delve, elevate, empower, enhance, foster, landscape, pivotal, robust, seamless, showcase, testament, underscore, vibrant.
- No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word. "The config surface" becomes "the config options".
- A word from the two lists above stays when it is a real technical term, such as a vector in math or a test harness.
- Use the plain word: "use", not "utilize" or "leverage".
- Say "is" or "has", not "serves as", "stands as", "boasts" or "features". "The app boasts a dark mode" becomes "The app has a dark mode".
- Cut filler. "In order to" becomes "to". Delete "it is important to note that".
- Cut adverbs or use a stronger verb. Give the number. "Significantly reduces memory use" becomes "cuts memory use from 2 GB to 500 MB", or "reduces memory use" if you have no numbers.
- One hedge at most. "This could potentially cause errors" becomes "This may cause errors".
- One name per thing. Repeat it. If you call it a "worker", do not call it a "processor" or an "executor" later.

## Sentences

- One idea per sentence. Split a sentence the reader has to reread.
- Active voice. "The records are deleted nightly" becomes "A cron job deletes the records nightly". The passive is fine when the actor is unknown or does not matter.
- Write whole sentences with their articles and verbs. Spell out arrows and abbreviations. "Config chg → restart svc" becomes "After you change the config, restart the service".
- Say what the thing does, not how it feels. Name the mechanism or the number. "Search feels effortless" becomes "Search shows results as you type".
- Cut a sentence that could appear unchanged in another project's documents, such as "We are committed to quality".
- Use the literal phrase instead of a metaphor, an aphorism, a figurative verb, or code described as a person. "The parser wants a string" becomes "The parser requires a string". "Bake the key into the image" becomes "Copy the key into the image".
- No "not just X, but Y". State the point.
- Do not force ideas into groups of three. List as many items as there really are.
- No trailing "-ing" phrase that adds no fact. "The job retries three times, ensuring reliability" becomes "The job retries three times". The same goes for "highlighting ...".
- No "from X to Y" unless X and Y are the two ends of a real scale. "From 5 to 50 users" is fine. "Everything from onboarding to analytics" becomes "onboarding and analytics".
- No vague sources, such as "experts believe". Name the source or delete the claim.

## Punctuation and format

- No em dashes, en dashes or hyphens used as dashes, and no parentheses in their place. Use a period or a comma. "The build failed — the cache was stale" becomes "The build failed. The cache was stale".
- A colon goes before a list or an example, never in the middle of a sentence to join two parts. "The fix is simple: restart the server" becomes "The fix is to restart the server".
- Do not bold every proper noun or acronym.
- No bold label and colon that repeats its line, such as "**Performance:** Performance improved". A bold lead-in that ends in a period and is followed by new detail is fine, such as "**Faster startup.** Plugins now load on first use".
- Sentence case headings: "How to install the plugin", not "How To Install The Plugin".
- No decorative emojis.
- Straight quotes (" and '), not curly ones (“ ” and ‘ ’).

## Tone

- No chatbot phrases, such as "I hope this helps!" or "Let me know if ...".
- No praise or agreement at the start, such as "Great question!" or "You're absolutely right". Answer directly.
- No generic conclusion, such as "The future looks bright". State a specific plan or fact, or stop.

## Vietnamese text

The rules above apply to Vietnamese too. Keep the English technical terms the author uses, such as "deploy" or "commit". Also look for these:

- Stock openings: "Trong bối cảnh ... ngày nay", "Trong thời đại số hiện nay", "Như chúng ta đã biết", "Hãy cùng tìm hiểu".
- Inflated words: "đóng vai trò then chốt", "bước tiến vượt bậc", "giải pháp toàn diện", "mạnh mẽ", "liền mạch", "nâng tầm", "minh chứng cho".
- A linking word on sentence after sentence: "Bên cạnh đó", "Hơn nữa", "Ngoài ra", "Đồng thời".
- A tail that adds no fact: ", giúp nâng cao hiệu quả công việc", ", từ đó mang lại trải nghiệm tốt hơn". Cut it.
- "không chỉ ... mà còn ..." and "không đơn thuần là ... mà là ...". State the point.
- Empty words: "tiến hành kiểm tra" becomes "kiểm tra", "thực hiện việc cập nhật" becomes "cập nhật", "một cách nhanh chóng" becomes "nhanh". Delete "điều quan trọng cần lưu ý là".
- Passive copied from English: "Báo cáo được tạo bởi hệ thống" becomes "Hệ thống tạo báo cáo".
- Stock hedges and endings: "Có thể nói", "Nhìn chung", "Tóm lại", "Hy vọng những thông tin trên hữu ích với bạn", "Đừng ngần ngại liên hệ nếu cần hỗ trợ thêm".

## Reread

After editing, read your edited version again. Delete every sentence that adds no information or repeats another sentence.

## Return

Return the edited text only. If you left something unchanged on purpose, say which in one sentence. If the text has none of these patterns, say so and return it unchanged.

<example>
Before: "It's not just a cache, it's a seamless, game-changing way to speed up builds."
After: "The cache speeds up builds."
</example>
