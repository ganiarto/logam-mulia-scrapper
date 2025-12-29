import scrapy


class LogamSpider(scrapy.Spider):
    name = "logam"
    allowed_domains = ["logammulia.com"]
    start_urls = [
        "https://logammulia.com/id/harga-emas-hari-ini"
    ]

    custom_settings = {
        "DOWNLOAD_DELAY": 2,
        "USER_AGENT": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        "PLAYWRIGHT_DEFAULT_NAVIGATION_TIMEOUT": 360_000,
    }

    def start_requests(self):
        yield scrapy.Request(
            self.start_urls[0],
            meta={
                "playwright": True,   # hanya untuk bypass CF
            },
            callback=self.parse
        )

    def parse(self, response):
        # DEBUG bukti HTML kebaca
        self.logger.info(f"STATUS CODE: {response.status}")

        # hanya ambil row yang benar-benar berisi data
        rows = response.css("table.table-bordered tr:has(td)")
        self.logger.info(f"ROWS FOUND: {len(rows)}")

        current_category = None

        for row in rows:
            # cek kalau ini baris kategori
            header = row.css("th::text").get()
            if header:
                current_category = header.strip()
                continue

            yield {
                "category": current_category,
                "weight": row.css("td:nth-child(1)::text").get().strip(),
                "price_base": row.css("td:nth-child(2)::text").get().strip(),
                "price_tax": row.css("td:nth-child(3)::text").get().strip(),
            }
