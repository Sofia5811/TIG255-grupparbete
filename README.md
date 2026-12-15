# TIG255-grupparbete
###### Länk till [google Docs](https://docs.google.com/document/d/1TIkNXobhSCKAwxxH14lrLjOewU4j0JYov4WVgX_Mp5Y/edit?usp=sharing)
skyddsrumsappen [ORIGINAL](https://sofia5811.github.io/TIG255-grupparbete/?v=39)


## Versioner av prototypen
- [**Version 1**](https://sofia5811.github.io/TIG255-grupparbete/v1/) (fryst, ändras inte): finns i mapp `v1`
- [**Version 2**](https://sofia5811.github.io/TIG255-grupparbete/v2/?v=2) (för vidare arbete): finns i mapp `v2`

Länken ovan till roten (ORIGINAL) är samma som version 1 tills vidare.

### Nytt i version 2: AI-chatt
- Under fliken **Frågor** finns rutan **Fråga AI-assistenten**. Man kan skriva en egen fråga eller trycka på en färdig fråga.
- AI:n (Claude Haiku 5.5) svarar utifrån de 8 närmaste skyddsrummen och MCF:s råd om larm och skyddsrum. Den ska inte hitta på uppgifter.
- Appen skickar bara frågan och de närmaste skyddsrummen, inte användarens exakta position.
- Utan internet döljs chatten. Kartan och Frågor och svar fungerar som vanligt.

**Säker server:** appen pratar inte direkt med Claude. Den går via vår egen server (Cloudflare Worker), som har API-nyckeln som en hemlighet. Nyckeln finns alltså aldrig i appen eller här på GitHub. Servern tar bara emot frågor från vår GitHub Pages-adress och har gränser: högst 20 frågor per person och dygn och högst 300 totalt per dygn.

| Fil | Vad den gör |
|---|---|
| `v2/ai-config.js` | Adressen till AI-servern. Töm den för att stänga av chatten. |
| `ai-server/worker.js` | Koden för servern (samma som ligger i Cloudflare). |
| [`ai-server/LÄSMIG.md`](ai-server/L%C3%84SMIG.md) | Steg för steg: så sätts servern upp, och vad man gör om något krånglar. |

Ser du inte AI-chatten? Ladda om sidan en gång, eftersom appen sparar en kopia i telefonen för att fungera utan nät.
