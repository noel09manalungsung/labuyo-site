"""Build the pricing, terms, privacy and refund pages of the Labuyo studio site.

Sources: tools/pricing-body.html, and terms-of-service.md, privacy-policy.md,
refund-policy.md and data-processing-agreement.md in apollo-exporter/docs (SpiceStack).
ChiliCompass: tools/chilicompass-body.html, and terms-of-service.md, privacy-policy.md and
data-processing-agreement.md in chilicompass/docs, published under /chilicompass/.
The header, footer and style come from index.html.
Run after editing any of them: python3 tools/build_legal.py
"""
import html
import os
import re

HOME = os.path.expanduser('~')
SITE = HOME + '/Documents/Github/labuyo-site'
DOCS = HOME + '/Documents/Github/apollo-exporter/docs'
CHILI_DOCS = HOME + '/Documents/Github/chilicompass/docs'

DOC_STYLE = '''  .doc { background: #fff; border: 1px solid var(--line); border-radius: 16px;
    padding: 32px; margin: 8px 0 48px; overflow-wrap: break-word; }
  .doc h1 { margin: 0 0 4px; font-size: 30px; letter-spacing: -0.5px; line-height: 1.2; }
  .doc h2 { font-size: 19px; margin: 28px 0 8px; }
  .doc li { margin: 6px 0; }
'''

PRICING_STYLE = '''  .price-hero { padding: 40px 0 72px; }
  .price-hero h1 { font-size: 46px; max-width: 720px; }
  .plans.three { grid-template-columns: repeat(3, minmax(0, 1fr)); max-width: none; }
  .plan h2 { margin: 0 0 6px; font-size: 18px; display: flex; align-items: center; gap: 8px; }
  .plan .plan-for { color: var(--muted); margin: 6px 0 18px; }
  .plan .button { display: block; text-align: center; }
  .plan ul.checks { list-style: none; padding: 0; margin: 20px 0 0; color: var(--ink); }
  .chip.save { background: #DCFCE7; color: #166534; }
  .benefits { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
  .benefit { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 24px; }
  .benefit h3 { margin: 0 0 6px; font-size: 18px; }
  .benefit p { margin: 0; color: var(--muted); }
  .compare { width: 100%; border-collapse: collapse; }
  .compare th, .compare td { text-align: left; padding: 14px 12px; border-bottom: 1px solid var(--line); }
  .compare tbody th { font-weight: 500; }
  .faq { max-width: 760px; }
  .faq details { background: #fff; border: 1px solid var(--line); border-radius: 12px;
    padding: 16px 20px; margin-bottom: 10px; }
  .faq summary { font-weight: 600; cursor: pointer; }
  .faq p { margin: 10px 0 0; color: var(--muted); }
  @media (max-width: 860px) {
    .price-hero { padding: 24px 0 48px; }
    .price-hero h1 { font-size: 36px; }
    .plans.three, .benefits { grid-template-columns: minmax(0, 1fr); }
    .compare th, .compare td { padding: 12px 6px; font-size: 14px; }
  }
'''

PRODUCT_STYLE = '''  .steps { max-width: 760px; padding-left: 22px; }
  .steps li { margin-bottom: 10px; }
  .compare td { color: var(--muted); }
'''

CHILI_DESCRIPTION = ('ChiliCompass exports your LinkedIn Sales Navigator people searches, lead '
                     'lists and company searches to CSV, Excel or JSON. Free, up to 2,500 rows a '
                     'day.')

CHILI_LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "ChiliCompass",
  "url": "https://labuyo.app/chilicompass/",
  "description": "A browser extension that exports LinkedIn Sales Navigator lead searches, lead lists and account searches to CSV, Excel or JSON.",
  "applicationCategory": "BusinessApplication",
  "operatingSystem": "Chrome",
  "image": "https://labuyo.app/og-chilicompass.png",
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD" },
  "publisher": { "@type": "Organization", "@id": "https://labuyo.app/#organization", "name": "Labuyo", "url": "https://labuyo.app/" }
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "ChiliCompass: export Sales Navigator leads to CSV or Excel",
  "description": "A 40-second demo with sample data: start a ChiliCompass export on a Sales Navigator lead search, watch it page through at a steady pace, and open the file.",
  "thumbnailUrl": "https://labuyo.app/media/chilicompass-demo.jpg",
  "contentUrl": "https://labuyo.app/media/chilicompass-demo.mp4",
  "embedUrl": "https://www.youtube.com/embed/odXovNbkWIs",
  "uploadDate": "2026-12-20",
  "duration": "PT41S",
  "publisher": { "@type": "Organization", "@id": "https://labuyo.app/#organization", "name": "Labuyo", "url": "https://labuyo.app/" }
}
</script>
'''

ARTICLE_STYLE = '''  .doc h2 { font-size: 22px; margin: 34px 0 10px; letter-spacing: -0.3px; }
  .doc h3 { font-size: 17px; margin: 22px 0 6px; }
  .doc .lead { font-size: 18px; margin: 10px 0 22px; max-width: none; }
  .doc ol li, .doc ul li { margin: 8px 0; }
  .doc .callout { background: var(--tint); border-radius: 12px; padding: 16px 18px; margin: 18px 0; }
  .doc .warn { background: var(--ground); border: 1px solid var(--line); border-radius: 12px;
    padding: 16px 18px; margin: 18px 0; }
  .doc .cta { display: flex; gap: 12px; flex-wrap: wrap; margin: 22px 0 6px; }
  .doc table { border-collapse: collapse; width: 100%; margin: 12px 0; font-size: 15px; }
  .doc th, .doc td { text-align: left; border-bottom: 1px solid var(--line); padding: 9px 8px;
    vertical-align: top; }
  .doc th { color: var(--muted); font-weight: 600; }
  .doc code { background: var(--ground); padding: 1px 6px; border-radius: 6px; font-size: 14px; }
'''

GUIDE_TITLE = 'Export Sales Navigator leads to CSV or Excel'
GUIDE_DESCRIPTION = ('Sales Navigator has no export button. What LinkedIn offers, the 2,500 and '
                     '1,000 result limits, how to split a big search, and how to save it safely.')
GUIDE_LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "How to export LinkedIn Sales Navigator leads to CSV or Excel",
  "description": "What LinkedIn offers, the 2,500 and 1,000 result limits, how to split a big search, and how to save it to a file safely.",
  "image": "https://labuyo.app/og-chilicompass.png",
  "datePublished": "2026-12-17T18:00:00+04:00",
  "dateModified": "2026-12-17T18:00:00+04:00",
  "author": { "@type": "Organization", "name": "Labuyo", "url": "https://labuyo.app/" },
  "publisher": { "@type": "Organization", "name": "Labuyo", "url": "https://labuyo.app/", "logo": { "@type": "ImageObject", "url": "https://labuyo.app/logo.png" } },
  "mainEntityOfPage": "https://labuyo.app/export-sales-navigator-leads/"
}
</script>
'''


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'https://[^\s<]+[^\s<.,;]', r'<a href="\g<0>">\g<0></a>', text)
    text = text.replace('support@labuyo.app',
                        '<a href="mailto:support@labuyo.app">support@labuyo.app</a>')
    text = text.replace('+971 52 155 9650', '<a href="tel:+971521559650">+971 52 155 9650</a>')
    text = re.sub(r'(?<![/\w])labuyo\.app/chilicompass/(privacy|terms|dpa)/?',
                  r'<a href="/chilicompass/\1/">labuyo.app/chilicompass/\1</a>', text)
    return re.sub(r'(?<![/\w])labuyo\.app/(privacy|pricing|refunds|terms|dpa)',
                  r'<a href="/\1/">labuyo.app/\1</a>', text)


def convert(md):
    out = []
    for block in re.split(r'\n{2,}', md.strip()):
        lines = block.split('\n')
        if block.startswith('# '):
            continue
        if block.startswith('## '):
            out.append('<h2>%s</h2>' % inline(block[3:]))
        elif block.startswith('- '):
            items = []
            for line in lines:
                if line.startswith('- '):
                    items.append(line[2:])
                else:
                    items[-1] += ' ' + line.strip()
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(i) for i in items) + '</ul>')
        elif block.startswith('Noel Manalungsung, trading as Labuyo\n'):
            out.append('<p>' + '<br>'.join(inline(line) for line in lines) + '</p>')
        else:
            out.append('<p>%s</p>' % inline(' '.join(line.strip() for line in lines)))
    return '\n'.join(out)


# Public site tag for Cloudflare Web Analytics (not a secret: it is meant to be in the page).
BEACON = ("""<!-- Cloudflare Web Analytics: no cookies; see the privacy policy, section 12 --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "845c52b935d14131b5dbf857398b2382"}'></script>""" + '\n')


def between(text, start, end):
    first = text.index(start)
    return text[first:text.index(end, first) + len(end)]


def write_page(template, folder, title, description, extra_style, main_html, *,
               image='og.png', head_extra='', og_type='website'):
    style = between(template, '<style>', '</style>').replace('</style>', extra_style + '</style>')
    # The home page's motion scripts: one in the head sets the 'motion' class, one at the end
    # reveals blocks on scroll. Copied so every built page moves the same way.
    motion_head = '\n' + between(template, "<script>\n  if ('IntersectionObserver'", '</script>')
    motion_body = between(template, '<script>\n  (function () {', '</script>') + '\n'
    url = f'https://labuyo.app/{folder}/'
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Labuyo</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Labuyo">
<meta property="og:image" content="https://labuyo.app/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{head_extra}{style}{motion_head}
</head>
<body>
{between(template, '<header>', '</header>')}
{main_html.strip()}
{between(template, '<footer>', '</footer>')}
{motion_body}{BEACON}</body>
</html>
'''
    os.makedirs(f'{SITE}/{folder}', exist_ok=True)
    with open(f'{SITE}/{folder}/index.html', 'w') as out:
        out.write(page)


def read(path):
    with open(path) as source:
        return source.read()


def main():
    template = read(SITE + '/index.html')
    legal = [
        ('privacy-policy.md', 'privacy', 'SpiceStack privacy policy',
         'What SpiceStack collects, why, who handles it, and how to delete it.'),
        ('terms-of-service.md', 'terms', 'SpiceStack Terms of Service',
         'The terms for using the SpiceStack extension and dashboard.'),
        ('refund-policy.md', 'refunds', 'SpiceStack refund policy',
         '14-day money-back guarantee on every SpiceStack payment.'),
        ('data-processing-agreement.md', 'dpa', 'SpiceStack Data Processing Agreement',
         'How Labuyo processes the leads you save in SpiceStack, as your processor.'),
    ]
    chili = [
        ('privacy-policy.md', 'chilicompass/privacy', 'ChiliCompass privacy policy',
         'What ChiliCompass collects, why, who handles it, and how to delete it.'),
        ('terms-of-service.md', 'chilicompass/terms', 'ChiliCompass Terms of Service',
         'The terms for using the ChiliCompass extension and dashboard.'),
        ('data-processing-agreement.md', 'chilicompass/dpa', 'ChiliCompass Data Processing Agreement',
         'How Labuyo processes the leads you save in ChiliCompass, as your processor.'),
    ]
    pages = [(DOCS, *page) for page in legal] + [(CHILI_DOCS, *page) for page in chili]
    for docs, source, folder, title, description in pages:
        body = convert(read(f'{docs}/{source}'))
        article = ('<main class="wrap" style="background:var(--ground);border-radius:20px;'
                   'padding-top:24px;padding-bottom:8px">\n<article class="doc">\n'
                   f'<h1>{title}</h1>\n{body}\n</article>\n</main>')
        image = 'og-chilicompass.png' if docs == CHILI_DOCS else 'og.png'
        write_page(template, folder, title, description, DOC_STYLE, article, image=image)
    write_page(template, 'pricing', 'SpiceStack pricing',
               'SpiceStack is free for 100 leads a day. Pro has no daily limit: $9 a month or '
               '$69 a year, with a 14-day money-back guarantee.',
               PRICING_STYLE, read(SITE + '/tools/pricing-body.html'))
    write_page(template, 'chilicompass', 'ChiliCompass: export Sales Navigator searches to a file',
               CHILI_DESCRIPTION, PRICING_STYLE + PRODUCT_STYLE,
               read(SITE + '/tools/chilicompass-body.html'),
               image='og-chilicompass.png', head_extra=CHILI_LD)
    write_page(template, 'export-sales-navigator-leads', GUIDE_TITLE, GUIDE_DESCRIPTION,
               DOC_STYLE + ARTICLE_STYLE, read(SITE + '/tools/sales-navigator-guide-body.html'),
               image='og-chilicompass.png', head_extra=GUIDE_LD, og_type='article')


if __name__ == '__main__':
    main()
