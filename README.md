<div align="center">

<img src="docs/assets/icon-512.png" width="108" alt="Free My TV Logo">

# Free My TV (for LG webOS)

**A fast, ad-free 60fps home screen for LG Smart TVs.**

The streaming apps you actually use on a clean shelf, live weather, crypto prices, and a light or dark theme that follows the sun.<br>
Open source. Zero ads. 100% Onboard. No root required.

[![License: MIT](https://img.shields.io/badge/License-MIT-0a84ff.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/LG_webOS-3.0_to_24+-30d158.svg)](#)
[![Performance](https://img.shields.io/badge/Render-60_FPS_Native-ff9f0a.svg)](#)
[![No Root](https://img.shields.io/badge/Root-Not_Required-brightgreen.svg)](#)

[**Install**](#-quick-install-2-minutes) · [**Features**](#-what-you-get) · [**Customize**](#%EF%B8%8F-make-it-yours-on-tv-customization) · [**Roadmap**](ROADMAP.md) · [**How It Works**](#%EF%B8%8F-how-it-works)

**🇺🇸 English** · [**🇧🇷 Português**](#free-my-tv-para-lg-webos)

<br>

<img src="docs/assets/preview.png" width="900" alt="Free My TV on LG webOS: app shelf, highlighted app, live weather and crypto market in the dark theme">

</div>


<details>
<summary><b>More screenshots</b> (rendered from the app in a desktop browser at 1920×1080)</summary>
<br>
<img src="docs/assets/screenshot-customize.png" width="440" alt="Customize modal: shelf apps, HDMI devices, city, clock and language">
<img src="docs/assets/screenshot-weather.png" width="440" alt="Weather and sun drawer with hourly forecast, sunrise and sunset">
<img src="docs/assets/screenshot-pt-br.png" width="440" alt="Free My TV in Brazilian Portuguese, light theme">
</details>

---

## ⚡ Why This Exists

Modern LG webOS (especially webOS 6, 22, 23, and 24) replaced the classic, snappy bottom card bar with a sluggish full-screen portal packed with:
- Auto-playing banner ads, shopping promotions, and "Trending Now" bloatware.
- 3 to 5 second lag spikes every time you press the Home button.
- Background telemetry and Automatic Content Recognition (ACR).

**Free My TV for webOS** brings the philosophy of [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv) and Apple tvOS natively to LG televisions—giving you an instantaneous, clean glass dashboard that lives right on your TV's internal flash memory.

---

## ✨ What You Get

- **🚫 Zero Ads. Ever.** No sponsored rows, no banner promos, no shopping widgets.
- **📺 Clean App Shelf.** Your favorite streaming apps and HDMI inputs front-and-center, launching natively in ~100ms via the webOS Luna bus. Flat design: no blur, glow or animations to slow the TV down.
- **⚙️ On-Screen Shelf Customizer.** Automatically detects installed apps on your LG TV so you can toggle which ones appear on your shelf using your remote.
- **🌗 Light, Dark or Auto.** Switch at the top of the home screen. Auto uses the light theme from sunrise to sunset in your city, and the dark one at night.
- **🌤️ Weather & Sun Drawer.** Click the temperature for an hourly forecast and exact sunrise/sunset times, powered by Open-Meteo.
- **📈 Crypto Market.** BTC, SOL, ETH and BNB in US dollars (USDT pairs) with the 24h change and a 24h chart. Prices refresh every minute and charts every 15 minutes from Binance's public market data. No key needed.
- **🌍 Multi-Language.** English, Português (Brasil), Español, Deutsch and Français, following your TV's language or picked in Customize → Language.
- **🌑 OLED-Safe Idle Screensaver.** A pure-black floating clock kicks in after a few minutes idle and gently shifts position to avoid burn-in—dismissed by any key or remote movement.
- **🎮 Full Magic Remote & D-Pad Support.** Point and click with the LG Magic Remote cursor, or fly across tiles with the directional arrow keys and scroll wheel.
- **💻 100% Onboard & Independent.** Installed as a native `.ipk` package on your TV. Your computer does **not** need to stay on.
- **🛡️ Safe & Reversible.** Works on stock unrooted TVs via official LG Developer Mode (or Homebrew Channel). Your factory home screen is untouched.

---

## 📊 Stock LG webOS Home vs. Free My TV

| Metric / Feature | Stock LG webOS 24 Home | Free My TV (webOS) |
|---|---|---|
| **Sponsored Ads & Banners** | ❌ 70%+ of screen real estate | ✅ **0% (Completely Ad-Free)** |
| **Cold Load Time** | ❌ 3.5 – 5.0 seconds | ✅ **< 0.2 seconds** |
| **Frame Rate** | ❌ Frequent UI frame drops | ✅ **Locked 60 FPS** |
| **OLED Burn-in Friendly** | ❌ Bright static ad banners | ✅ **Dark Theme & Black Screensaver** |
| **PC Required After Install** | N/A | ✅ **No (Runs 100% Onboard)** |
| **Root Required** | N/A | ✅ **No (Official Dev Mode)** |

---

## 🚀 Quick Install (2 Minutes)

All you need is an LG Smart TV (webOS 3.0+) and a computer or Android phone on the same Wi-Fi for the initial 2-minute install.

### Step 1: Enable Developer Mode on the TV
1. Open the **Apps / LG Content Store** on your TV, search for **`Developer Mode`**, and install it.
2. Open **Developer Mode**, sign in with your free LG Developer account ([webostv.developer.lge.com](https://webostv.developer.lge.com)), and switch **Dev Mode Status** to **ON**.
3. After the TV restarts, open **Developer Mode** again and toggle **Key Server** to **ON**. Note the **IP Address** and 6-character **Passphrase** on screen.

> [!NOTE]
> While **Key Server** is ON, anyone on your Wi-Fi who knows the passphrase can fetch the TV's SSH key. Turn it **OFF** (and Dev Mode too, if you like) once the install finishes. The installer records the TV's SSH host key on first use (`~/.ssh/webos_tv_known_hosts`) and asks you to confirm a TV found by network discovery (`-y` skips the question; pass the TV's IP to skip discovery). The passphrase is asked interactively; for scripts use `FMTV_PASSPHRASE` or `--passphrase-stdin` rather than a command-line argument.

### Step 2A: Automated One-Command Install (Recommended)
Run our automated Python installer—it discovers your TV on the network, pairs the SSH key, packages the app, and installs it:

```bash
git clone https://github.com/danielthejoker18/FreeMyTvWebOS.git
cd FreeMyTvWebOS
python scripts/install.py
```

### Step 2B: GUI Install via webOS Dev Manager
1. Install [webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop/releases) (`winget install webosbrew.webOSDevManager` on Windows).
2. Connect your TV using the IP and Passphrase.
3. Download [`dist/org.webos.freemytv_1.2.5_all.ipk`](dist/org.webos.freemytv_1.2.5_all.ipk) and click **Install .ipk**.

### Step 2C: Install from Android Phone via Termux (No PC Needed)
Don't have a computer? You can install Free My TV directly from an Android phone on the same Wi-Fi:

1. Install **Termux from [F-Droid](https://f-droid.org/packages/com.termux/)** *(do not use the Google Play Store version as it is outdated and unsupported)*.
2. Ensure your phone and LG TV are connected to the **same Wi-Fi network** (not a guest Wi-Fi).
3. Open Termux, install dependencies, and run the installer:

```bash
pkg update -y
pkg install -y git python openssh python-cryptography
git clone https://github.com/danielthejoker18/FreeMyTvWebOS.git
cd FreeMyTvWebOS
python scripts/install.py
```

4. The script discovers your TV on the network. When prompted, enter the 6-character **Passphrase** currently shown in the Developer Mode app on the TV.

> [!NOTE]
> Install `python-cryptography` via `pkg install` as shown above. Running `pip install cryptography` on Termux may fail because it attempts to compile native Rust/C extensions on device.

> [!TIP]
> **Make It Your 1-Second Home Key (Quick Access):**
> While inside **Free My TV** on your TV, **press and hold number `1`** (or hold `0` to open Quick Access) on your Magic Remote and assign **Free My TV** to key **`1`**. Now, holding **`1`** from anywhere on your TV jumps straight into your clean glass hub in half a second!

---

## ⚙️ Make It Yours (On-TV Customization)

Two small icons at the top of the home screen open **Reorder** (arrows) and **Customize** (sliders); their names appear when you focus them.

In **Reorder**, select a tile and press OK to pick it up, use Left/Right to move it, then OK to place it. Choose **Done** to save. Back or Cancel discards changes.

Launch messages use the app or console name and report unavailable apps, failures, or no response after eight seconds. Repeated presses are ignored while a launch is pending; browser previews explain that launching requires an LG TV.

Under **HDMI Devices**, press a port to cycle through HDMI, PS5, PS4, Xbox, Nintendo Switch, and Gaming PC, then choose **Save & Apply**. These are manual, per-port choices; connected consoles are not automatically detected. The tile keeps launching the same HDMI input. Cancel discards pending changes, and Reset Defaults clears device choices when saved.

The shelf displays bundled brand logos for PS5, PS4, Xbox, Nintendo Switch, and the streaming apps in the default catalog (including Netflix). These logos work offline. Other installed apps use icons supplied by webOS when accessible; missing or unreadable icons fall back to a readable app name.

Some newer webOS releases block Developer Mode apps from listing installed apps. On those TVs, a one-time on-screen prompt asks to allow Free My TV; accept it so your installed apps appear in Customize.

| Setting | What It Does |
|---|---|
| **App Shelf Selector** | Auto-discovers apps installed on your TV (`listLaunchPoints`) so you can pick up to 8 favorites for your shelf. |
| **City Name** | Type any city (e.g., `São Paulo`, `Lisbon`, `New York`) for live Open-Meteo weather and accurate local sunset times, or leave blank for the default, Aparecida de Goiânia (or your approximate location, if *Auto-locate by IP* is on). |
| **Clock Format** | Toggle between `24-Hour (20:30)` and `12-Hour (8:30 PM)` display. |

---

## 🗺️ Roadmap & Things to Come

See the full [ROADMAP.md](ROADMAP.md) for detailed technical specifications.

- [x] **v1.0 — Core 60fps Glass Engine:** Native Luna app launching, Magic Remote + D-Pad spatial nav, 1-command installer.
- [x] **v1.1 — Live Weather, Sunset Themes & On-TV Customizer:** Open-Meteo integration, TMDB + zero-key live trending feed, and interactive app shelf editor.
- [x] **v1.2 — Reordering, Quick Drawer & Languages:** D-Pad tile reordering, weather drawer, bundled brand icons, and `EN`/`PT-BR`/`ES`/`DE`/`FR` support. Trailer deep-links from TMDB picks; per-service title deep-links are still open.
- [ ] **v1.3 — OLED Care Screensaver & Wake-on-LAN 📅:** Built-in pixel-shifting 4K ambient screensaver and automatic Wake-on-LAN packet sender to wake your gaming PC when selecting HDMI.
- [ ] **v1.4 — Official Homebrew Repo & Home Button Hook 🚀:** One-click installation from the `webosbrew.org` on-TV store and optional physical Home button binding for rooted TVs.
- [ ] **v2.0 — Smartphone QR Companion & Smart Home Hub 🌟:** Scan a QR code to configure settings from your phone and trigger Home Assistant lighting webhooks.

---

## 🔒 Network Requests This App Makes

| Service | Purpose | When |
|---|---|---|
| Open-Meteo (`api.open-meteo.com`, `geocoding-api.open-meteo.com`) | Weather, sunrise/sunset, city lookup | Always (uses your city, or Aparecida de Goiânia by default) |
| Binance (`data-api.binance.vision`) | BTC, SOL, ETH and BNB prices and 24h charts | Every minute (charts: every 15) while the home screen is visible |
| ipapi.co | Approximate location from your public IP | **Only if enabled** in Customize → *Auto-locate by IP* |

No telemetry, no ads, no other destinations.

---

## 🛠️ How It Works

```
free-my-webos/
├── app/
│   ├── appinfo.json       # webOS package manifest & permissions
│   ├── index.html         # Self-contained 60fps UI, weather, crypto & Luna bridge
│   ├── webOSTV.js         # Official LG webOS JavaScript service library
│   └── assets/            # App icons & splash screens
├── dist/
│   └── org.webos.freemytv_1.2.5_all.ipk
├── docs/                  # Live preview & visual assets
└── scripts/
    ├── build.py           # Cross-platform .ipk compiler (ares-package + pure Python fallback)
    └── install.py         # Automated SSDP TV discovery, SSH key pairing & Luna installer
```

- **Zero Framework Bloat:** Written in pure, hardware-accelerated HTML5, CSS3, and vanilla JavaScript. The entire `.ipk` package is under **80 KB**.
- **Direct Luna Bus IPC:** Calls `luna://com.webos.applicationManager/launch` directly from the TV's local web engine (with automatic fallback to `luna://org.webosbrew.hbchannel.service/exec`).

---

## 🤝 Credits & License

- Inspired by [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv) (for Google TV).
- Built for the [webOS Homebrew](https://webosbrew.org/) and LG TV community.
- Weather data by [Open-Meteo](https://open-meteo.com/) · Crypto prices by [Binance](https://www.binance.com/).

Released under the [MIT License](LICENSE). Fork it, vibe code it, make your TV yours.

---
---

<div align="center">

<img src="docs/assets/icon-512.png" width="108" alt="Logo do Free My TV">

# Free My TV (para LG webOS)

**Uma home screen rápida, sem anúncios e a 60fps para Smart TVs LG.**

Os apps de streaming que você realmente usa em uma prateleira limpa, clima ao vivo, cotação de criptomoedas e tema claro ou escuro que acompanha o sol.<br>
Código aberto. Zero anúncios. 100% independente na TV. Sem necessidade de root.

[![License: MIT](https://img.shields.io/badge/License-MIT-0a84ff.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/LG_webOS-3.0_to_24+-30d158.svg)](#)
[![Performance](https://img.shields.io/badge/Render-60_FPS_Native-ff9f0a.svg)](#)
[![No Root](https://img.shields.io/badge/Root-Not_Required-brightgreen.svg)](#)

[**Instalar**](#-instalação-rápida-2-minutos) · [**Recursos**](#-o-que-você-ganha) · [**Personalizar**](#%EF%B8%8F-deixe-do-seu-jeito-personalização-na-tv) · [**Roadmap**](ROADMAP.md) · [**Como Funciona**](#%EF%B8%8F-como-funciona)

[**🇺🇸 English**](#free-my-tv-for-lg-webos) · **🇧🇷 Português**

<br>

<img src="docs/assets/preview.png" width="900" alt="Free My TV no LG webOS: prateleira de apps, app em destaque, clima ao vivo e mercado cripto no tema escuro">

</div>

---

## ⚡ Por Que Isso Existe

O webOS moderno da LG (especialmente webOS 6, 22, 23 e 24) substituiu a clássica barra de cards rápida por um portal de tela cheia lento e cheio de:
- Banners de anúncios automáticos, promoções de compras e lixo de "Em Alta".
- Travamentos de 3 a 5 segundos toda vez que você aperta o botão Home.
- Telemetria em segundo plano e Reconhecimento Automático de Conteúdo (ACR).

**Free My TV para webOS** traz a filosofia do [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv) e da Apple tvOS nativamente para as TVs LG — te dando um painel de vidro instantâneo e limpo que roda direto na memória flash interna da sua TV.

---

## ✨ O Que Você Ganha

- **🚫 Zero Anúncios. Nunca.** Sem linhas patrocinadas, sem banners promocionais, sem widgets de compras.
- **📺 Prateleira de Apps Limpa.** Seus apps de streaming e entradas HDMI favoritos em destaque, abrindo nativamente em ~100ms via o barramento Luna do webOS. Design plano: sem desfoque, brilho ou animações que pesem na TV.
- **⚙️ Personalizador de Prateleira na Tela.** Detecta automaticamente os apps instalados na sua TV LG para você escolher quais aparecem na prateleira usando o controle remoto.
- **🌗 Claro, Escuro ou Auto.** Troque no topo da tela inicial. O Auto usa o tema claro do nascer ao pôr do sol da sua cidade, e o escuro à noite.
- **🌤️ Gaveta de Clima e Sol.** Clique na temperatura para ver a previsão hora a hora e os horários exatos de nascer/pôr do sol, via Open-Meteo.
- **📈 Mercado Cripto.** BTC, SOL, ETH e BNB em dólar (pares USDT) com a variação e o gráfico de 24h. Os preços atualizam a cada minuto e os gráficos a cada 15 minutos pelos dados públicos da Binance. Sem chave.
- **🌍 Multi-idioma.** English, Português (Brasil), Español, Deutsch e Français, seguindo o idioma da TV ou escolhido em Personalizar → Language.
- **🌑 Screensaver Seguro para OLED.** Um relógio flutuante em tela totalmente preta aparece após alguns minutos parado e muda de posição aos poucos para evitar marcação de imagem — some com qualquer tecla ou movimento do controle.
- **🎮 Suporte Completo ao Magic Remote e D-Pad.** Aponte e clique com o cursor do Magic Remote da LG, ou navegue pelos cards com as setas direcionais e a roda de rolagem.
- **💻 100% Independente na TV.** Instalado como um pacote `.ipk` nativo na sua TV. Seu computador **não** precisa ficar ligado.
- **🛡️ Seguro e Reversível.** Funciona em TVs de fábrica sem root via o Developer Mode oficial da LG (ou Homebrew Channel). Sua home screen de fábrica fica intocada.

---

## 📊 LG webOS de Fábrica vs. Free My TV

| Métrica / Recurso | LG webOS 24 de Fábrica | Free My TV (webOS) |
|---|---|---|
| **Anúncios e Banners Patrocinados** | ❌ Mais de 70% da tela | ✅ **0% (Totalmente Sem Anúncios)** |
| **Tempo de Carregamento Frio** | ❌ 3,5 a 5,0 segundos | ✅ **< 0,2 segundos** |
| **Taxa de Quadros** | ❌ Quedas de frame frequentes | ✅ **60 FPS Travados** |
| **Amigável contra Burn-in de OLED** | ❌ Banners de anúncio estáticos e claros | ✅ **Tema Escuro e Protetor de Tela Preto** |
| **PC Necessário Após a Instalação** | N/A | ✅ **Não (Roda 100% na TV)** |
| **Root Necessário** | N/A | ✅ **Não (Dev Mode Oficial)** |

---

## 🚀 Instalação Rápida (2 Minutos)

Tudo que você precisa é de uma Smart TV LG (webOS 3.0+) e um computador ou celular Android na mesma rede Wi-Fi para a instalação inicial de 2 minutos.

### Passo 1: Ativar o Developer Mode na TV
1. Abra a **LG Content Store** na sua TV, procure por **`Developer Mode`** e instale.
2. Abra o **Developer Mode**, entre com sua conta gratuita de desenvolvedor LG ([webostv.developer.lge.com](https://webostv.developer.lge.com)) e mude o **Dev Mode Status** para **ON**.
3. Depois da TV reiniciar, abra o **Developer Mode** de novo e ative o **Key Server**. Anote o **Endereço IP** e a **Senha** de 6 caracteres mostrados na tela.

> [!NOTE]
> Enquanto o **Key Server** estiver ativo, quem estiver no seu Wi-Fi e souber a senha pode baixar a chave SSH da TV. Desative-o assim que a instalação terminar. O instalador registra a chave de host da TV no primeiro uso (`~/.ssh/webos_tv_known_hosts`) e pede confirmação para a TV encontrada na rede (`-y` pula a pergunta). A senha é pedida de forma interativa; em scripts use `FMTV_PASSPHRASE` ou `--passphrase-stdin`, nunca como argumento.

### Passo 2A: Instalação Automática em Um Comando (Recomendado)
Rode nosso instalador Python automatizado — ele descobre sua TV na rede, pareia a chave SSH, empacota o app e instala:

```bash
git clone https://github.com/danielthejoker18/FreeMyTvWebOS.git
cd FreeMyTvWebOS
python scripts/install.py
```

### Passo 2B: Instalação via Interface Gráfica (webOS Dev Manager)
1. Instale o [webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop/releases) (`winget install webosbrew.webOSDevManager` no Windows).
2. Conecte sua TV usando o IP e a Senha.
3. Baixe o [`dist/org.webos.freemytv_1.2.5_all.ipk`](dist/org.webos.freemytv_1.2.5_all.ipk) e clique em **Install .ipk**.

### Passo 2C: Instalação pelo Celular Android via Termux (Sem PC)
Não tem um computador por perto? Você pode instalar o Free My TV direto pelo seu celular Android na mesma rede Wi-Fi:

1. Instale o **Termux pelo [F-Droid](https://f-droid.org/packages/com.termux/)** *(não use a versão da Google Play Store, pois está descontinuada e sem suporte)*.
2. Garanta que o celular e a TV LG estejam na **mesma rede Wi-Fi** (não use rede de convidados).
3. Abra o Termux, instale as dependências e rode o instalador:

```bash
pkg update -y
pkg install -y git python openssh python-cryptography
git clone https://github.com/danielthejoker18/FreeMyTvWebOS.git
cd FreeMyTvWebOS
python scripts/install.py
```

4. O script encontrará sua TV na rede. Quando solicitado, digite a **Senha (Passphrase)** de 6 caracteres exibida no app Developer Mode da TV.

> [!NOTE]
> Instale o `python-cryptography` via `pkg install` como indicado acima. Executar `pip install cryptography` no Termux pode falhar ao tentar compilar extensões nativas em Rust/C no dispositivo.

> [!TIP]
> **Transforme em Sua Tecla de Acesso Rápido (1 Segundo):**
> Dentro do **Free My TV** na sua TV, **segure o número `1`** (ou segure `0` para abrir o Acesso Rápido) no Magic Remote e atribua o **Free My TV** à tecla **`1`**. Agora, segurar **`1`** de qualquer lugar da TV te leva direto para o seu painel de vidro limpo em meio segundo!

---

## ⚙️ Deixe do Seu Jeito (Personalização na TV)

Dois ícones no topo da tela inicial abrem **Reordenar** (setas) e **Personalizar** (controles deslizantes); o nome aparece quando você foca neles.

| Configuração | O Que Faz |
|---|---|
| **Seletor de Prateleira de Apps** | Descobre automaticamente os apps instalados na sua TV (`listLaunchPoints`) para você escolher até 8 favoritos para sua prateleira. |
| **Nome da Cidade** | Digite qualquer cidade (ex.: `São Paulo`, `Lisboa`, `Nova York`) para clima ao vivo via Open-Meteo e horários precisos de pôr do sol, ou deixe em branco para usar o padrão, Aparecida de Goiânia (ou sua localização aproximada, se *Localizar por IP* estiver ligado). |
| **Formato do Relógio** | Alterne entre exibição em `24 Horas (20:30)` ou `12 Horas (8:30 PM)`. |

---

## 🗺️ Roadmap e Próximos Passos

Veja o [ROADMAP.md](ROADMAP.md) completo para as especificações técnicas detalhadas.

- [x] **v1.0 — Motor de Vidro 60fps:** Abertura nativa de apps via Luna, navegação espacial com Magic Remote + D-Pad, instalador em 1 comando.
- [x] **v1.1 — Clima ao Vivo, Temas de Pôr do Sol e Personalizador na TV:** Integração com Open-Meteo, TMDB + feed de tendências sem chave, e editor interativo da prateleira de apps.
- [x] **v1.2 — Reordenação, Gaveta Rápida e Idiomas:** reordenação por D-Pad, gaveta do clima, ícones de marca embutidos e suporte a `EN`/`PT-BR`/`ES`/`DE`/`FR`. Deep-link de trailers do TMDB; deep-links por serviço ainda em aberto.
- [ ] **v1.3 — Proteção de Tela OLED e Wake-on-LAN 📅:** Protetor de tela ambiente 4K com deslocamento de pixels embutido e envio automático de pacotes Wake-on-LAN para acordar seu PC gamer ao selecionar o HDMI.
- [ ] **v1.4 — Repositório Oficial no Homebrew e Atalho do Botão Home 🚀:** Instalação em um clique pela loja na TV do `webosbrew.org` e vínculo opcional do botão físico Home para TVs com root.
- [ ] **v2.0 — Companheiro QR no Celular e Hub Smart Home 🌟:** Escaneie um QR code para configurar pelo celular e disparar webhooks de iluminação do Home Assistant.

---

## 🔒 Conexões de Rede do App

| Serviço | Para quê | Quando |
|---|---|---|
| Open-Meteo (`api.open-meteo.com`, `geocoding-api.open-meteo.com`) | Clima, nascer/pôr do sol e busca da cidade | Sempre (usa sua cidade ou Aparecida de Goiânia por padrão) |
| Binance (`data-api.binance.vision`) | Cotação e gráfico de 24h de BTC, SOL, ETH e BNB | A cada minuto (gráficos: a cada 15) com a tela inicial visível |
| ipapi.co | Localização aproximada pelo seu IP público | **Só se ativado** em Personalizar → *Auto-locate by IP* |

Sem telemetria, sem anúncios, sem outros destinos.

---

## 🛠️ Como Funciona

```
free-my-webos/
├── app/
│   ├── appinfo.json       # Manifesto do pacote webOS e permissões
│   ├── index.html         # UI 60fps autocontida, clima, cripto e ponte com o Luna
│   ├── webOSTV.js         # Biblioteca oficial de serviços JavaScript do LG webOS
│   └── assets/            # Ícones e telas de splash do app
├── dist/
│   └── org.webos.freemytv_1.2.5_all.ipk
├── docs/                  # Preview ao vivo e recursos visuais
└── scripts/
    ├── build.py           # Compilador .ipk multiplataforma (ares-package + fallback em Python puro)
    └── install.py         # Descoberta de TV via SSDP, pareamento de chave SSH e instalador via Luna
```

- **Zero Dependência de Frameworks:** Escrito em HTML5, CSS3 e JavaScript puro acelerado por hardware. O pacote `.ipk` inteiro tem menos de **80 KB**.
- **IPC Direto pelo Barramento Luna:** Chama `luna://com.webos.applicationManager/launch` diretamente do motor web local da TV (com fallback automático para `luna://org.webosbrew.hbchannel.service/exec`).

---

## 🤝 Créditos e Licença

- Inspirado por [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv) (para Google TV).
- Feito para a comunidade [webOS Homebrew](https://webosbrew.org/) e de TVs LG.
- Dados de clima por [Open-Meteo](https://open-meteo.com/) · Cotações por [Binance](https://www.binance.com/).

Lançado sob a [Licença MIT](LICENSE). Faça um fork, modifique como quiser, deixe a TV do seu jeito.
