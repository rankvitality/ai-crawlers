# AI crawlers

A reference list of 27 AI crawlers, search crawlers, and robots.txt control tokens, maintained by [RankVitality](https://rankvitality.com). Every entry links to the operator's own documentation. Last verified: December 27, 2026.

To check what your robots.txt allows for these crawlers, use the [RankVitality AI crawler checker](https://rankvitality.com/tools/ai-crawler-checker).

| Crawler | Operator | robots.txt token | Purpose | Follows robots.txt | Source |
| --- | --- | --- | --- | --- | --- |
| GPTBot | OpenAI | `GPTBot` | training | Yes | [OpenAI docs](https://developers.openai.com/api/docs/bots) |
| OAI-SearchBot | OpenAI | `OAI-SearchBot` | search | Yes | [OpenAI docs](https://developers.openai.com/api/docs/bots) |
| ChatGPT-User | OpenAI | `ChatGPT-User` | user-triggered | Unclear | [OpenAI docs](https://developers.openai.com/api/docs/bots) |
| ClaudeBot | Anthropic | `ClaudeBot` | training | Yes | [Anthropic docs](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Claude-SearchBot | Anthropic | `Claude-SearchBot` | search | Yes | [Anthropic docs](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Claude-User | Anthropic | `Claude-User` | user-triggered | Yes | [Anthropic docs](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Googlebot | Google | `Googlebot` | search | Yes | [Google docs](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) |
| Google-Extended | Google | `Google-Extended` | training and grounding control | Yes | [Google docs](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) |
| Google-CloudVertexBot | Google | `Google-CloudVertexBot` | search | Yes | [Google docs](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) |
| PerplexityBot | Perplexity | `PerplexityBot` | search | Yes | [Perplexity docs](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |
| Perplexity-User | Perplexity | `Perplexity-User` | user-triggered | No | [Perplexity docs](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |
| Applebot | Apple | `Applebot` | search and training | Yes | [Apple docs](https://support.apple.com/en-us/119829) |
| Applebot-Extended | Apple | `Applebot-Extended` | training control | Yes | [Apple docs](https://support.apple.com/en-us/119829) |
| Meta-ExternalAgent | Meta | `Meta-ExternalAgent` | training and indexing | Yes | [Meta docs](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) |
| Meta-WebIndexer | Meta | `Meta-WebIndexer` | search | Yes | [Meta docs](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) |
| Meta-ExternalFetcher | Meta | `Meta-ExternalFetcher` | user-triggered | Unclear | [Meta docs](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) |
| Amazonbot | Amazon | `Amazonbot` | training and product improvement | Yes | [Amazon docs](https://developer.amazon.com/docs/amazonbot/amazonbot) |
| Amzn-SearchBot | Amazon | `Amzn-SearchBot` | search | Yes | [Amazon docs](https://developer.amazon.com/docs/amazonbot/amazonbot) |
| Amzn-User | Amazon | `Amzn-User` | user-triggered | Unclear | [Amazon docs](https://developer.amazon.com/docs/amazonbot/amazonbot) |
| CCBot | Common Crawl | `CCBot` | open web archive | Yes | [Common Crawl docs](https://commoncrawl.org/ccbot) |
| Bytespider | ByteDance | `Bytespider` | search | Unclear | [ByteDance docs](https://zhanzhang.toutiao.com/docs/intro/26899) |
| Bingbot | Microsoft | `Bingbot` | search | Yes | [Microsoft docs](https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0) |
| MistralAI-Training | Mistral AI | `MistralAI-Training` | training | Yes | [Mistral AI docs](https://docs.mistral.ai/robots/) |
| MistralAI-Index | Mistral AI | `MistralAI-Index` | search | Yes | [Mistral AI docs](https://docs.mistral.ai/robots/) |
| MistralAI-User | Mistral AI | `MistralAI-User` | user-triggered | Yes | [Mistral AI docs](https://docs.mistral.ai/robots/) |
| DuckAssistBot | DuckDuckGo | `DuckAssistBot` | search | Yes | [DuckDuckGo docs](https://duckduckgo.com/duckduckgo-help-pages/results/duckassistbot) |
| YouBot | You.com | `YouBot` | search | Yes | [You.com docs](https://you.com/docs/youbot) |

## Notes on specific entries

- **Google-Extended** and **Applebot-Extended** are control tokens, not separate crawlers. Google-Extended controls the use of crawled content for Google's generative AI training and for grounding outside Google Search. Applebot-Extended controls whether content crawled by Applebot can train Apple's foundation models.
- **Googlebot**, **Bingbot**, and **Bytespider** are general search crawlers. ByteDance documents Bytespider as the crawler for Toutiao Search; that page does not describe AI training or robots.txt behavior.
- **Unclear** means the operator does not say, or says the crawler may ignore robots.txt in some cases. OpenAI says robots.txt rules may not apply to ChatGPT-User. Meta says Meta-ExternalFetcher may bypass them, and Amazon says Amzn-User may not follow all directives.
- **Perplexity-User** generally ignores robots.txt rules because a user requested the fetch, according to Perplexity.
- **Cohere** is not in the table. [Cohere's crawler documentation](https://docs.cohere.com/docs/cohere-web-crawlers) says it does not currently use Cohere bots to crawl web content for training generative AI foundation models. It names `Coherebot` as the token to block if it starts doing so.
- Microsoft will honor the shared `__usage_ai-training` robots.txt preference starting February 1, 2027. Google plans to support it in early 2027. See [Microsoft's announcement](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) and [Google's crawler documentation](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers).

## Files

| File | Contents |
| --- | --- |
| [`crawlers.json`](crawlers.json) | The full dataset, including user agent strings |
| [`crawlers.csv`](crawlers.csv) | The same data as CSV |
| [`crawlers.schema.json`](crawlers.schema.json) | JSON Schema for `crawlers.json` |
| [`test_crawlers.py`](test_crawlers.py) | Validation tests using only the Python standard library |

### Fields

| Field | Meaning |
| --- | --- |
| `name` | Crawler or control token name |
| `operator` | Company or organization responsible for it |
| `robots_token` | Value to use after `User-agent:` in robots.txt |
| `user_agent` | An example user agent published by the operator, or `null` if the operator does not publish one |
| `purpose` | What the operator uses it for |
| `respects_robots_txt` | `true` if the operator says it follows robots.txt, `false` if it says it generally does not, `null` if unknown or conditional |
| `source_url` | Official documentation |
| `last_verified` | Date the entry was last checked against its source |

In the CSV, `null` values are empty cells. Some operators publish several user agent strings for the same crawler; this dataset includes one of them. Version numbers change, so match log entries on the crawler's token rather than the full string. Any client can send a fake user agent. Check the operator's documentation for IP ranges or reverse DNS if you need to verify a request.

## Using the data

Block two training crawlers while allowing ChatGPT search:

```text
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: OAI-SearchBot
Allow: /
```

Read the JSON with Python:

```python
import json

with open("crawlers.json", encoding="utf-8") as f:
    crawlers = json.load(f)

for c in crawlers:
    if c["purpose"] == "training":
        print(c["operator"], c["robots_token"])
```

Read it with Node.js:

```js
import { readFileSync } from "node:fs";

const crawlers = JSON.parse(readFileSync("crawlers.json", "utf8"));
const search = crawlers.filter((c) => c.purpose === "search");
console.log(search.map((c) => c.robots_token));
```

## Validation

Requires Python 3.9 or later and no installed packages:

```bash
python3 -m unittest -v test_crawlers.py
```

The tests check the JSON against the schema and confirm that the CSV and the table in this README match it.

## Corrections

If an operator changes its crawlers or you find an error, open an issue with a link to the official documentation, or email [hi@rankvitality.com](mailto:hi@rankvitality.com).

## License

[MIT](LICENSE), Copyright (c) 2026 RankVitality.
