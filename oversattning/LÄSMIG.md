# Översättningar (v2)

Alla texter i appen finns på svenska och 11 andra språk: engelska, tyska, franska, spanska,
italienska, polska, finska, serbokroatiska (BKS), persiska, arabiska och somaliska.

- `nycklar.json`: alla svenska texter i appen, i nummerordning.
- `sprak/<kod>.txt`: en rad per text, `nummer<TAB>översättning`.
- `bygg_i18n.py`: bygger `v2/i18n.js` och kontrollerar att `{platshållare}` och HTML-taggar stämmer.

I koden översätts en text med `tr('Svensk text')` eller `tr('Om {d}', {d: ...})`.
Namn på skyddsrum, adresser, kommuner och sparade platser översätts inte.

Ny eller ändrad svensk text: lägg till den sist i `nycklar.json`, lägg till samma nummer i varje
språkfil och kör `python3 oversattning/bygg_i18n.py` från repots rot. En text som saknar
översättning visas på svenska.
