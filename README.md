# Cloud browser index

Public prices and features of hosted browsers for AI agents and automation: browsers that run on a provider's servers, are driven over the Chrome DevTools Protocol (Playwright, Puppeteer or an agent framework), and are billed for the time they run.

Every cell comes from the provider's own public page, linked in the row, with the date it was read. The data lives in [`providers.json`](providers.json); the table below is generated from it.

**Maintained by [Browser Use](https://browser-use.com), which is one of the providers listed.** We keep it neutral on purpose: rows are alphabetical, there are no scores or rankings, and any provider can correct its own row or add itself by pull request. Corrections that make Browser Use look worse get merged the same way as any other.

<!-- table:start -->
| Provider | Per browser-hour | Residential proxy | Stealth + CAPTCHA, no paid plan | Subscription needed | HIPAA BAA | Self-host | Sources | Checked |
|---|---|---|---|---|---|---|---|---|
| [Anchor](https://anchorbrowser.io) | $0.05, plus $0.01 per browser created | $8/GB | No. CAPTCHA from $50/mo, full stealth from $2,000/mo | Yes, past 5 free credits a month | Enterprise plan | Bring your own cloud or on-prem, Enterprise plan | [1](https://docs.anchorbrowser.io/pricing) [2](https://anchorbrowser.io/pricing) | 2026-12-08 |
| [Browser Use Cloud](https://browser-use.com) | $0.06 (US projects created before 2026-11-13 keep $0.02) | $5/GB | Yes, included in the browser-hour price | No, pay as you go after a $1 one-time credit | Every plan, self-serve (US region) | On-prem for enterprise, through sales | [1](https://browser-use.com/pricing) | 2026-12-08 |
| [Browserbase](https://www.browserbase.com) | $0.12 on the $20/mo plan, $0.10 on the $99/mo plan | $12/GB or $10/GB by plan | No. From the $20/mo plan | Yes, past 1 free browser hour | Scale/Enterprise, through sales | No. Cloud only, private cloud options for large enterprise | [1](https://www.browserbase.com/pricing) | 2026-12-08 |
| [Browserless](https://www.browserless.io) | About $0.18 to $0.24 overage (units-based) | About $9 to $12/GB (6 units per MB) | CAPTCHA only, within 1,000 free units a month | Yes, past 1,000 free units a month | Available (listed under security and compliance) | Yes. Docker or Kubernetes; commercial use needs a license | [1](https://www.browserless.io/pricing) [2](https://github.com/browserless/browserless) | 2026-12-08 |
| [Hyperbrowser](https://www.hyperbrowser.ai) | $0.10 | $10/GB | No. From the $30/mo plan | Yes, past 5,000 free credits | None listed | None listed | [1](https://www.hyperbrowser.ai/pricing) | 2026-12-08 |
| [Kernel](https://www.kernel.sh) | $0.48 headful (default), $0.06 headless, billed per second | No per-GB price; capped at 5 GB ($30/mo) or 20 GB ($200/mo) | Yes | No | Enterprise plan | Browser image is open source (Apache-2.0), runs in Docker | [1](https://www.kernel.sh/docs/info/pricing) [2](https://github.com/kernel/kernel-images) | 2026-12-08 |
| [Steel](https://steel.dev) | $0.10, or $0.08 on the $250/mo plan | $10/GB, or $6/GB on the $250/mo plan | No. Stealth browser on Enterprise; CAPTCHA $3 per 1,000 | No, pay as you go after $30 one-time credits | $250/mo Scale plan or Enterprise | Yes. steel-browser is open source (Apache-2.0), runs in Docker | [1](https://steel.dev/pricing) [2](https://github.com/steel-dev/steel-browser) | 2026-12-08 |
<!-- table:end -->

## Columns

- **Per browser-hour:** list price per hour of browser time on the public pricing page. Enterprise and committed-use prices are not listed.
- **Residential proxy:** list price for residential or home-IP proxy traffic.
- **Stealth + CAPTCHA, no paid plan:** whether stealth mode and CAPTCHA solving are available without a paid monthly plan.
- **Subscription needed:** whether a monthly plan is needed to keep running past the free allowance.
- **HIPAA BAA:** whether a Business Associate Agreement is offered, and on which plan.
- **Self-host:** whether you can run it on your own infrastructure.

Prices change often. Check the linked source before you commit to anything.

## Not included

- **Benchmark scores.** Every public stealth or reliability benchmark we know of is run by a vendor, including our own. Comparing vendors on those numbers here would not be neutral, so this index sticks to facts each provider publishes about itself.
- Consumer remote-browser and browser-isolation products (Kasm, Browser.lol, Puffin and similar). They are a different product.

## Contributing

Pull requests are welcome from anyone, including every provider listed.

1. Edit `providers.json`. Keep providers in alphabetical order.
2. Every changed cell needs a public `https://` source in `sources` and an updated `checked` date. A pricing page, docs page or trust page is fine; a sales call is not.
3. Run `python3 scripts/render.py` to regenerate the table, and `python3 scripts/render.py --check` to verify. CI runs the same check.
4. New providers: a hosted, CDP-driven browser product with a public pricing page.

If you work for a provider, say so in the pull request. We do.

## License

Data and code under the [MIT License](LICENSE).
