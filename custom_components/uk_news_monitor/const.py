"""Constants for UK News Monitor."""
DOMAIN = "uk_news_monitor"
PLATFORMS = ["sensor"]
DEFAULT_SCAN_INTERVAL = 15
MIN_SCAN_INTERVAL = 5
MAX_SCAN_INTERVAL = 60
CONF_SCAN_INTERVAL = "scan_interval"
MAX_ARTICLES = 30
REQUEST_TIMEOUT = 20

FEEDS = {
    "uk": {
        "name": "BBC UK",
        "url": "https://feeds.bbci.co.uk/news/uk/rss.xml",
        "source": "BBC News",
    },
    "local": {
        "name": "BBC Stoke & Staffordshire",
        "url": "https://feeds.bbci.co.uk/news/england/stoke_and_staffordshire/rss.xml",
        "source": "BBC News",
    },
}
