# UK News Monitor

A Home Assistant custom integration that collects BBC News RSS headlines and exposes them as sensors.

**Initial release scope:** BBC UK and BBC Stoke & Staffordshire. Additional providers (including The Guardian and GDELT) are planned for later releases.

## Features

- BBC UK headlines.
- BBC Stoke & Staffordshire local headlines.
- No API key or paid subscription required.
- Configurable refresh interval (5–60 minutes; default 15 minutes).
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
4. Search for UK News Monitor and complete setup.

## Sensors

The integration creates two sensors:
- `sensor.uk_news_monitor_uk_headlines` — BBC UK
- `sensor.uk_news_monitor_local_headlines` — BBC Stoke & Staffordshire

Each sensor state is the number of articles currently available. The `articles` attribute contains id, title, summary, link, published, image, source, feed and feed_name fields.

Additional attributes: `feed_url`, `last_error` and `article_count`.

## Dashboard example

Replace the entity ID with the one shown in your Home Assistant entity registry if it differs:

    type: markdown
    title: UK Headlines
    content: |
      {% set articles = state_attr('sensor.uk_news_monitor_uk_headlines', 'articles') or [] %}
      {% for article in articles[:10] %}
      **[{{ article.title }}]({{ article.link }})**
      {{ article.summary }}
      <small>{{ article.published }}</small>
      ---
      {% endfor %}

## Data sources and attribution

- BBC UK: https://feeds.bbci.co.uk/news/uk/rss.xml
- BBC Stoke & Staffordshire: https://feeds.bbci.co.uk/news/england/stoke_and_staffordshire/rss.xml

Article content, trademarks and images remain the property of their respective rights holders. This integration stores feed metadata and links users to the original publisher; it does not republish full articles. Review the BBC's current feed terms and attribution requirements before public redistribution or commercial use.

## Development status

Initial development release. Live feed access, Hassfest, HACS validation and installation testing are still required before considering the integration production-ready.

## License

MIT. See LICENSE.
