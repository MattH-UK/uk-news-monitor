# UK News Monitor

> **DEPRECATED — SUPERSEDED BY UNIVERSAL NEWS MONITOR**
>
> UK News Monitor has been superseded by [Universal News Monitor](https://github.com/MattH-UK/universal-news-monitor).
>
> Universal News Monitor supports multiple RSS and Atom feeds, configurable feed management and independent sensors.
>
> **New installations should use Universal News Monitor.** Existing UK News Monitor installations can continue to operate, but new features and development will focus on the replacement integration.

A Home Assistant custom integration that collects RSS news headlines and exposes them as sensors.

## Features

- BBC UK headlines included automatically.
- One configurable local RSS feed, chosen by the user during setup.
- Default local feed: BBC Stoke & Staffordshire.
- No API key or paid subscription required for the included BBC feeds.
- Configurable refresh interval (5–60 minutes; default 15 minutes).
- Change the local feed name, RSS URL and refresh interval later in the integration options.
- Article title, summary, URL, publication date and image URL exposed as sensor attributes.
- Independent feed handling: a temporary failure of one feed does not hide the other.
- Last successful articles are retained during a temporary feed outage.

## Installation

### HACS custom repository

Once a tagged release is available, add MattH-UK/uk-news-monitor to HACS as an Integration custom repository and install UK News Monitor.

### Manual installation

1. Copy custom_components/uk_news_monitor into config/custom_components/.
2. Restart Home Assistant.
3. Go to Settings → Devices & services → Add integration.
4. Search for UK News Monitor.
5. Enter a name and RSS URL for your local news feed. The UK BBC feed is added automatically.

The default local feed is BBC Stoke & Staffordshire. Users can enter another RSS feed URL during setup or change it later in the integration options.

## Sensors

The integration creates two sensors:

- `sensor.uk_news_monitor_uk_headlines` — BBC UK.
- `sensor.uk_news_monitor_local_headlines` — the user's configured local feed.

Each sensor state is the number of articles currently available. The `articles` attribute contains id, title, summary, link, published, image, source, feed and feed_name fields.

Additional attributes include `feed_name`, `feed_url`, `last_error` and `article_count`.

## Dashboard

An example two-column newspaper-style dashboard view is provided in `dashboard/uk-news-view.yaml`. It displays national headlines alongside the user's configured local feed.

## Data sources and attribution

- BBC UK: https://feeds.bbci.co.uk/news/uk/rss.xml
- Default local feed (BBC Stoke & Staffordshire): https://feeds.bbci.co.uk/news/england/stoke_and_staffordshire/rss.xml

The local feed can be any compatible RSS feed URL supplied by the user. Article content, trademarks and images remain the property of their respective rights holders. This integration stores feed metadata and links users to the original publisher; it does not republish full articles. Review each feed provider's current terms and attribution requirements before public redistribution or commercial use.

## Development status

Version 0.2.0 adds a configurable local RSS feed. Live feed access, Hassfest, HACS validation and installation testing should be completed before considering the integration production-ready.

## License

MIT. See LICENSE.
