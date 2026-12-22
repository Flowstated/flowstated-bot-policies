"""Builds the static Terms of Service + Privacy Policy site for the Flowstated Discord bots. Run: python build.py
Output goes next to this file (index.html, <bot>/terms.html, <bot>/privacy.html, style.css). Edit the dicts below, re-run, push."""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
CONTACT = "nicomilliken@gmail.com"
UPDATED = "2026-11-06"

CSS = """:root{--bg:#fff;--fg:#1c1f26;--mut:#5b6270;--ac:#5b4bdb;--bd:#e3e5ea}
@media(prefers-color-scheme:dark){:root{--bg:#16181d;--fg:#e8eaf0;--mut:#9aa1b0;--ac:#9a8cff;--bd:#2a2e38}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,Segoe UI,sans-serif}
main{max-width:760px;margin:0 auto;padding:24px 16px 64px}h1{font-size:1.7rem;margin:.2em 0}h2{font-size:1.15rem;margin-top:1.8em;border-bottom:1px solid var(--bd);padding-bottom:.2em}
a{color:var(--ac)}.mut{color:var(--mut);font-size:.9rem}table{border-collapse:collapse;width:100%;font-size:.93rem}td,th{border:1px solid var(--bd);padding:6px 8px;text-align:left;vertical-align:top}
nav a{margin-right:14px}.fr{border-top:2px solid var(--bd);margin-top:3em;padding-top:1em}"""

BOTS = {
    "bugticketbot": {
        "name": "Flowstated Bugs", "kind": "bug-ticket and client-onboarding bot",
        "what": "turns bug reports and crash logs from Flowstated apps into tickets, runs the client sign-up form in the Flowstated Bugs server, assigns language and client roles, and (only when switched on) sends App Updater version reminders.",
        "data": [
            ("Onboarding form", "Your Discord user ID and tag, language, computer name, Windows version and drives, network type, apps you want, free-text notes, request status and dates.", "Until you ask for deletion, or you are removed as a client."),
            ("Role and language choices", "Your Discord user ID and four yes/no flags (English, French, client, existing client).", "Until you ask for deletion."),
            ("Computer links", "A computer name linked to your Discord user ID, used for update reminders.", "Until you ask for deletion."),
            ("Expected-person list", "A Discord username or user ID, computer name and language the owner entered about you so the bot recognises you.", "Removed when you finish sign-up or on request."),
            ("Activity log", "One line per button or form use: time, action, your Discord user ID and username. Never the form contents.", "Your lines are erased by /deletemydata."),
            ("Bug tickets and crash logs", "App name, app version, computer name and error text from Flowstated apps. These contain no Discord information.", "Kept to track the bug; contact us to have a report removed."),
        ],
        "extra": "The bot does not read your messages (it does not use the message-content privilege) and it never receives screenshots or videos.",
        "dm": "It may post public announcements (for example \"Fixed\") in the server.",
    },
    "dropbot": {
        "name": "Flowstated Drops", "kind": "limited-edition release tracker", "updated": "2026-11-08",
        "what": "tracks limited-edition and anniversary product releases by country, posts reviewed alerts, and pings you for items on your wishlist. It also lets members add second-hand (used) store websites and search them with /used. It never buys anything and never handles payment; links go to the retailer's own website.",
        "data": [
            ("Wishlist", "Your Discord user ID, the keywords you add, and optional price targets and currency.", "Until you remove them or ask for deletion."),
            ("Follows", "Your Discord user ID and the drops you follow.", "Until you unfollow or ask for deletion."),
            ("Language and countries", "Your Discord user ID, the language(s) you joined and the countries you picked.", "Until you ask for deletion."),
            ("Suggestions", "Your Discord user ID and the product or shop page you suggested.", "Until you ask for deletion."),
            ("Alert history", "Your Discord user ID and an internal price number so you are not alerted twice for the same price.", "Until you ask for deletion."),
            ("Direct-message opt-in", "Your Discord user ID, the language you pressed it in and the time of your last digest, if you chose private messages. Private messages cover only your own list, the items you follow and the stores you linked or picked, never what other members added. At most one digest a day; each new digest replaces the previous one, so the bot also keeps the IDs of its last digest messages to delete them.", "Until you turn it off or ask for deletion."),
            ("Used-store alerts", "Your Discord user ID, the used stores you picked for private messages and the language you picked them in. The bot sends at most one private message a day, only with new listings that match your wishlist keywords.", "Until you turn a store off or ask for deletion."),
            ("Stores and shop pages you link", "The store or shop page, its name and region, tied to your Discord user ID so that only you (and members who pick that store themselves) are messaged about it. When you use /deletemydata the link to you is removed; the owner decides whether the page stays. The bot reads those public pages politely: it follows robots.txt, identifies itself as FlowstatedDropBot and backs off when a site says no.", "Until the owner removes the store or you ask for deletion."),
        ],
        "extra": "The bot does not read your messages (it does not use the message-content privilege). Prices come from public headlines and shop pages and may be wrong or out of date: always check the retailer.",
        "dm": "",
    },
    "updatesbot": {
        "name": "Flowstated Radar", "kind": "game updates, leaks and resets bot", "updated": "2026-12-23",
        "what": "posts patch notes, downtime alerts, news, leaks (always labelled unconfirmed) and weekly resets for Fortnite, Warframe and any other game the server owner adds, in English and French, and offers one ping-role button per game. Members can also save Warframe price watches, alerts and mastered items, and send in suggestions and builds.",
        "data": [
            ("Roles", "Discord stores which game ping roles you pressed. The bot keeps no copy of that list.", "Managed by Discord; press the button again to leave."),
            ("Mastered Warframe items", "Your Discord user ID and the items you marked as mastered with /mastery.", "Until you remove them with /mastery remove or /mastery reset."),
            ("Price watches", "Your Discord user ID, the item, your price, your language and the start date.", "60 days, or until you stop them with /unwatch."),
            ("Fissure and Darvo alerts", "Your Discord user ID, what you want to be told about, your language and the start date.", "60 days, or until you stop them with /fissurealert-stop or /darvoalert-stop."),
            ("Weekly and Baro alerts", "Your Discord user ID, your language and the start date.", "Until you switch them off with /weeklyalert or /baroalert."),
            ("Suggestions", "Your Discord user ID and name, your language, and the title and text you sent. Your suggestion is posted in the server.", "Until you ask for deletion."),
            ("Warframe builds", "Your Discord user ID and name, your language, the build details, notes and screenshots you sent. Approved builds are posted in the server.", "Until the build is rejected, replaced or deleted, or you ask for deletion."),
            ("Leak reports", "Public posts by accounts that report game leaks: account name, text and link, kept to compare sources.", "About 3 days."),
            ("Feed state", "Keys of articles already posted, so nothing is posted twice. No personal data.", "Pruned after 120 days."),
        ],
        "extra": "The bot does not store what members write in normal channels. It uses Discord's message-content permission to repost updates from its own private inbox channels, which the server owner fills by following announcement channels. In the Warframe builds channels, and in direct messages while you have a build form open, it takes the screenshots you send; messages in the builds channels are then removed. If your direct messages are closed when an alert is due, your alerts of that kind are removed.",
        "dm": "",
    },
}


def page(title, body, root="../"):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><link rel="stylesheet" href="{root}style.css"></head><body><main>'
            f'<nav><a href="{root}index.html">All bots</a></nav>{body}</main></body></html>')


def privacy(b):
    rows = "".join(f"<tr><td>{html.escape(a)}</td><td>{html.escape(c)}</td><td>{html.escape(d)}</td></tr>" for a, c, d in b["data"])
    en = f"""<h1>{b['name']}: Privacy Policy</h1><p class="mut">Last updated {b.get('updated', UPDATED)}</p>
<p>{b['name']} is a {b['kind']} for Discord, run by Flowstated ("we"). It {b['what']}</p>
<h2>What we store</h2><table><tr><th>Item</th><th>What</th><th>How long</th></tr>{rows}</table>
<p>{html.escape(b['extra'])} {html.escape(b['dm'])}</p>
<h2>Where it lives</h2><p>On a private server we run ourselves. Nothing is sold, shared with advertisers or used for profiling. Discord itself processes your messages and account under its own <a href="https://discord.com/privacy">Privacy Policy</a>.</p>
<h2>Your rights</h2><p>{'Use <code>/deletemydata</code> in the server to erase everything the bot stores about you, or email' if b['name']!='Flowstated Radar' else 'You can stop your own watches and alerts with the commands above. For everything else, email'} <a href="mailto:{CONTACT}">{CONTACT}</a> to ask what we hold, to correct it, or to have it deleted. We answer within 30 days.</p>
<h2>Children</h2><p>The bot is for people old enough to use Discord under Discord's own rules.</p>
<h2>Changes</h2><p>If this policy changes, the date above changes.</p>"""
    if b["name"] != "Flowstated Bugs":
        return en
    fr = f"""<div class="fr" lang="fr"><h1>Flowstated Bugs : politique de confidentialité</h1><p class="mut">Dernière mise à jour : {b.get('updated', UPDATED)}</p>
<p>Flowstated Bugs est un bot Discord de tickets de bogues et d'inscription des clients, géré par Flowstated (« nous »). Il transforme les rapports de bogue et journaux de plantage des applications Flowstated en tickets, gère le formulaire d'inscription, attribue les rôles de langue et de client et, seulement s'il est activé, envoie des rappels de version d'App Updater.</p>
<h2>Ce que nous conservons</h2><ul>
<li>Formulaire d'inscription : votre identifiant et pseudo Discord, langue, nom de l'ordinateur, version de Windows et disques, type de réseau, applications voulues, notes libres, statut et dates. Conservé jusqu'à votre demande de suppression ou votre retrait.</li>
<li>Choix de rôles et de langue, liens d'ordinateur, liste de personnes attendues : votre identifiant Discord avec les indicateurs ou noms d'ordinateur associés. Conservés jusqu'à votre demande de suppression.</li>
<li>Journal d'activité : une ligne par bouton ou formulaire (heure, action, identifiant et nom d'utilisateur), jamais le contenu. Vos lignes sont effacées par /deletemydata.</li>
<li>Tickets et journaux de plantage : nom de l'application, version, nom de l'ordinateur, texte d'erreur. Aucune donnée Discord.</li></ul>
<p>Le bot ne lit pas vos messages et ne reçoit jamais de captures d'écran ni de vidéos.</p>
<h2>Où</h2><p>Sur un serveur privé que nous gérons. Rien n'est vendu ni partagé. Discord traite vos messages et votre compte selon sa propre <a href="https://discord.com/privacy">politique</a>.</p>
<h2>Vos droits</h2><p>Utilisez <code>/deletemydata</code> sur le serveur pour tout effacer, ou écrivez à <a href="mailto:{CONTACT}">{CONTACT}</a> pour savoir ce que nous conservons, le corriger ou le supprimer. Réponse sous 30 jours.</p></div>"""
    return en + fr


def terms(b):
    en = f"""<h1>{b['name']}: Terms of Service</h1><p class="mut">Last updated {b.get('updated', UPDATED)}</p>
<p>By using {b['name']} (the bot), you agree to these terms. If you do not agree, stop using the bot and leave its server.</p>
<h2>The service</h2><p>The bot {b['what']} It is provided free of charge, as is, with no promise that it will always be online or accurate.</p>
<h2>Your use</h2><ul><li>Follow the <a href="https://discord.com/terms">Discord Terms of Service</a> and <a href="https://discord.com/guidelines">Community Guidelines</a>.</li>
<li>Do not abuse the bot: no spam, no attempts to break it, overload it or get around its limits, and no illegal or harmful content in anything you submit.</li>
<li>Anything you type into a form or suggestion must be yours to share.</li></ul>
<h2>No advice, no warranty</h2><p>Information (including prices, stock and release dates) is for convenience only and may be wrong. {'Check the retailer before buying; the bot never buys for you or handles payment. ' if b['name']=='Flowstated Drops' else ''}To the extent the law allows, we are not liable for loss from using or not being able to use the bot.</p>
<h2>Access and changes</h2><p>We may change, pause or stop the bot, or remove anyone from it, at any time. We may update these terms; the date above changes when we do. Continued use means you accept the update.</p>
<h2>Your data</h2><p>See the <a href="privacy.html">Privacy Policy</a>.</p>
<h2>Contact</h2><p><a href="mailto:{CONTACT}">{CONTACT}</a></p>"""
    if b["name"] != "Flowstated Bugs":
        return en
    fr = f"""<div class="fr" lang="fr"><h1>Flowstated Bugs : conditions d'utilisation</h1><p class="mut">Dernière mise à jour : {b.get('updated', UPDATED)}</p>
<p>En utilisant Flowstated Bugs (le bot), vous acceptez ces conditions. Sinon, cessez de l'utiliser et quittez son serveur.</p>
<ul><li>Le service est gratuit, fourni tel quel, sans promesse de disponibilité ni d'exactitude.</li>
<li>Respectez les <a href="https://discord.com/terms">Conditions d'utilisation de Discord</a> et les <a href="https://discord.com/guidelines">Règles de la communauté</a>.</li>
<li>Pas d'abus : pas de spam, pas de tentative de le casser ou de contourner ses limites, pas de contenu illégal ou nuisible.</li>
<li>Ce que vous saisissez doit pouvoir être partagé par vous.</li>
<li>Nous pouvons modifier, suspendre ou arrêter le bot, ou retirer quelqu'un, à tout moment, et mettre à jour ces conditions (la date change).</li>
<li>Dans la mesure permise par la loi, nous ne sommes pas responsables des pertes liées à l'utilisation du bot.</li>
<li>Vos données : voir la <a href="privacy.html">politique de confidentialité</a>. Contact : <a href="mailto:{CONTACT}">{CONTACT}</a></li></ul></div>"""
    return en + fr


def main():
    open(os.path.join(HERE, "style.css"), "w", encoding="utf-8").write(CSS)
    items = ""
    for slug, b in BOTS.items():
        os.makedirs(os.path.join(HERE, slug), exist_ok=True)
        for fn, fnc in (("terms", terms), ("privacy", privacy)):
            open(os.path.join(HERE, slug, fn + ".html"), "w", encoding="utf-8").write(page(f"{b['name']} {fn.title()}", fnc(b)))
        items += f'<li><strong>{b["name"]}</strong>: <a href="{slug}/terms.html">Terms of Service</a> · <a href="{slug}/privacy.html">Privacy Policy</a></li>'
    body = (f'<h1>Flowstated Discord bots</h1><p>Terms of Service and Privacy Policy for each bot. Contact: <a href="mailto:{CONTACT}">{CONTACT}</a></p><ul>{items}</ul>'
            f'<p class="mut">Last updated {UPDATED}</p>')
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page("Flowstated Discord bots", body, root=""))
    print("built", len(BOTS) * 2 + 2, "files")


if __name__ == "__main__":
    main()
