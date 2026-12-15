# AI-chatten i Skyddsrumsappen (version 2)

Under fliken **Frågor** i version 2 finns rutan **Fråga AI-assistenten**. Den skickar frågan till en liten server som vi själva äger (en *Cloudflare Worker*). Servern skickar frågan vidare till Claude (AI-modellen `claude-haiku-5-5`) och skickar tillbaka svaret.

```
Appen (GitHub Pages)  →  vår server (Cloudflare Worker, har nyckeln)  →  Claude
```

## Varför en egen server?

- **API-nyckeln syns aldrig i appen.** Den ligger bara som en hemlighet i Cloudflare. Allt i GitHub är offentligt, så nyckeln får aldrig ligga där.
- **Bara vår app får fråga.** Servern svarar bara på anrop från `https://sofia5811.github.io`.
- **Spärrar mot höga kostnader:** högst 20 frågor per person (IP-adress) och dygn, högst 300 frågor totalt per dygn, högst 500 tecken per fråga och högst 1024 tokens per svar.
- **Lite data skickas.** Appen skickar bara frågan och de 8 närmaste skyddsrummen (adress, platser, avstånd). Inte hela registret, och inte användarens exakta position.
- **Appen fungerar utan AI.** Utan nät, eller om servern är avstängd, döljs chatten. Kartan och Frågor och svar fungerar som vanligt.

## Vad kostar det?

En fråga kostar ungefär 0,04 cent (under 1 öre). Med dagsgränsen 300 frågor blir det högst cirka 1–2 kr per dygn, och oftast nästan inget. Cloudflares gratisnivå räcker.

---

## Så kopplar ni in den (cirka 20 minuter)

Menynamnen kan skilja sig lite från texten nedan om sidorna har ändrats.

### Steg 1. Skapa en API-nyckel hos Anthropic

1. Gå till **https://platform.claude.com** och skapa ett konto (eller logga in).
2. Gå till **Billing** (fakturering) och köp krediter för **5 USD** (cirka 50–55 kr). Låt **Auto-reload** vara **avstängt**. Då kan det aldrig kosta mer än det ni har köpt.
3. Gå till **Limits** och sätt en **spend limit** (utgiftsgräns) per månad på **5 USD**, om sidan erbjuder det. Det är en extra spärr.
4. Gå till **API Keys** och klicka **Create Key**. Döp den till `skyddsrumsappen`.
5. **Kopiera nyckeln** (den börjar med `sk-ant-`). Den visas bara en gång. Klistra **inte** in den i GitHub, i chatten eller i ett dokument. Ni behöver den i steg 4.

### Steg 2. Skapa servern (Worker) hos Cloudflare

1. Gå till **https://dash.cloudflare.com** och skapa ett gratiskonto.
2. Välj **Workers & Pages** i menyn och klicka **Create** (Skapa).
3. Välj **Start with Hello World** (eller "Create Worker").
4. Döp den till `skyddsrum-ai` och klicka **Deploy**.
5. Klicka **Edit code** (Redigera kod). Ta bort all kod som står där.
6. Öppna filen [`ai-server/worker.js`](worker.js) här i GitHub, kopiera **allt** och klistra in i Cloudflare.
7. Klicka **Deploy** uppe till höger.
8. Skriv upp adressen till servern. Den ser ut ungefär så här: `https://skyddsrum-ai.DITTNAMN.workers.dev`

### Steg 3. Skapa en räknare (KV) för dagsgränserna

1. I Cloudflare, välj **Storage & Databases** och sedan **Workers KV** (eller **KV**).
2. Klicka **Create** (Skapa namespace) och döp den till `skyddsrum-rl`.
3. Gå tillbaka till **Workers & Pages** → `skyddsrum-ai` → **Bindings** (eller **Settings** → **Bindings**).
4. Klicka **Add binding** → **KV namespace**.
5. Skriv **Variable name**: `RL` (exakt så, med stora bokstäver) och välj `skyddsrum-rl`. Spara.

### Steg 4. Lägg in API-nyckeln som hemlighet

1. Gå till `skyddsrum-ai` → **Settings** → **Variables and Secrets**.
2. Klicka **Add**. Välj typ **Secret** (Hemlighet), inte Text.
3. **Variable name**: `ANTHROPIC_API_KEY`
4. **Value**: klistra in nyckeln från steg 1.
5. Klicka **Deploy** (eller Save and deploy).

### Steg 5. Koppla appen till servern

1. Öppna filen [`v2/ai-config.js`](../v2/ai-config.js) i GitHub och klicka på pennan (Edit).
2. Ändra raden till er adress från steg 2, till exempel:
   ```js
   window.SR_AI_URL='https://skyddsrum-ai.DITTNAMN.workers.dev';
   ```
3. Klicka **Commit changes**.
4. Vänta 1–2 minuter. Öppna sedan version 2, gå till **Frågor** och testa en fråga.

Ni kan också skicka adressen till Claude i projektet, så lägger Claude in den.

---

## Om något inte fungerar

| Det står i appen | Gör så här |
|---|---|
| "AI-chatten är inte påslagen ännu." | Adressen saknas i `v2/ai-config.js` (steg 5). Ladda om sidan efter några minuter. |
| "Servern är inte färdiginställd" | Hemligheten `ANTHROPIC_API_KEY` (steg 4) eller kopplingen `RL` (steg 3) saknas eller är felstavad. |
| "Ingen kontakt med AI-tjänsten" | Fel adress i `ai-config.js`, eller så har ni testat från en annan adress än `https://sofia5811.github.io` (till exempel en fil på datorn). |
| "AI-tjänsten svarade inte som den skulle" | Kontrollera att nyckeln är rätt och att det finns krediter kvar hos Anthropic. I Cloudflare: `skyddsrum-ai` → **Logs** visar felet. |
| "Du har ställt många frågor i dag" | Gränsen 20 frågor per dygn och person. Den nollställs vid midnatt (UTC). |

## Ändra inställningar

Högst upp i `worker.js` finns gränserna: `PER_IP_DAY`, `TOTAL_DAY`, `MAX_Q`, `MAX_TOKENS` och modellen `MODEL`. Ändra i Cloudflare-editorn och klicka **Deploy**. Kom ihåg att också ändra samma sak i `worker.js` här i GitHub så att de är lika.

Reglerna för hur AI:n ska svara (systemprompten) står i `SYSTEM` i `worker.js`. Där står också fakta från MCF om larm, packning med mera, samma som i appens Frågor och svar.

**Stänga av AI-chatten:** sätt `window.SR_AI_URL='';` i `v2/ai-config.js`. Eller ta bort hemligheten i Cloudflare.

**Efter kursen:** radera API-nyckeln på platform.claude.com och servern i Cloudflare.
