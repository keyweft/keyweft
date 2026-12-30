<!-- Generated from keyweft's source for each release. Do not edit. -->
# Options

Change them with `:set`, or put `set` lines in `keyweftrc`.

| Option | Short | Values | Default | What it does |
|---|---|---|---|---|
| `tabs` |  | top, left, hidden | top | Where the tab list is drawn. |
| `loaded-tabs` |  | 1 to 1000 | 10 | How many tabs keep their page in memory; the ones shown longest ago are unloaded. |
| `renderers` |  | 1 to 100 | 8 | How many renderer processes run at once, one for each site. Past it, tabs of other sites shown longest ago are unloaded; only pages in view can take it over. Other sites' frames have up to 8 more between them, which unload no tab. |
| `timeoutlen` | `tm` | 0 to 10000 | 1000 | Milliseconds to wait for the next key when keys could still become a longer binding. |
| `statusbar` |  | bottom, top, hidden | bottom | Where the status bar is drawn; hidden, it shows over the page only while typing, waiting for keys or showing a message. |
| `chrome` |  | on (`chrome`), off (`nochrome`) | on | Off, only the page shows; the status bar comes over it only while typing, waiting for keys or showing a message. |
| `scrolloff` | `so` | 0 to 999 | 0 | Lines of 20 CSS pixels kept above and below a search match. |
| `ignorecase` | `ic` | on (`ignorecase`), off (`noignorecase`) | on | Searches ignore case. |
| `smartcase` | `scs` | on (`smartcase`), off (`nosmartcase`) | on | With ignorecase, a search with a capital letter matches case. |
| `hlsearch` | `hls` | on (`hlsearch`), off (`nohlsearch`) | on | Highlight every match of a search; off, only the current one. |
| `incsearch` | `is` | on (`incsearch`), off (`noincsearch`) | on | Search as the pattern is typed. |
| `wrapscan` | `ws` | on (`wrapscan`), off (`nowrapscan`) | on | Searches go round the end of the page. |
| `images` |  | on (`images`), off (`noimages`) | on | Load pages' images. setlocal images (or noimages) sets it for the shown page's site, and is kept. |
| `frames` |  | on (`frames`), off (`noframes`) | on | Show the documents of pages' frames, which asks their sites for them; they run no scripts yet. noframes turns that off: each frame keeps its box and its link, and its site is asked for nothing until you follow it. |
| `javascript` | `js` | on (`javascript`), off (`nojavascript`) | on | Run pages' scripts, in renderers that run in a sandbox (on Windows and Linux for now; on macOS scripts don't run yet). setlocal javascript (or nojavascript) sets it for the shown page's site, and is kept. Reload to see a change. |
| `editor` |  | text, up to 4096 bytes | (empty) | The program &lt;C-e> edits a field in, waiting until you close it, with its arguments: set editor=gvim\ -f (a backslash before each space, or double quotes around a path with spaces). It must wait until you close the file: gvim needs -f and code --wait. Empty, it is $VISUAL or $EDITOR, else Notepad on Windows and vi elsewhere. edit-external! stops waiting. |
| `passthrough-sites` |  | text, up to 4096 bytes | (empty) | Sites whose pages open in passthrough mode, where every key but &lt;S-Esc> goes to the page: set passthrough-sites=mail.example.com,docs.example.org. A site takes in the hosts under it, and *.example.com means the same; an address takes in only itself. &lt;S-Esc> leaves for that page, and a page of another site ends passthrough these sites started. |
| `devtools` |  | on (`devtools`), off (`nodevtools`) | off | Let js run code in the shown page's world, as its own scripts would: what it comes to, and what the page writes to its console, show in :console. Off, :console only shows what pages wrote. |
| `extension-updates` |  | on (`extension-updates`), off (`noextension-updates`) | on | Check the Chrome Web Store and addons.mozilla.org for updates of the extensions installed from them, every few hours, as Chrome does. An update that asks for more waits for your yes. :extension update checks now. |
| `link-targets` |  | on (`link-targets`), off (`nolink-targets`) | on | A link's target opens a new tab (_blank), or the tab of its name. Off, every link loads in its own tab; Ctrl-click, middle click and F still open new ones. It is about your clicks on links only: forms and scripts keep their targets. |
| `default-font` |  | text, up to 200 bytes | serif | The font of a page's text that names none: serif, as in other browsers, sans-serif, or a family's name (set default-font=Noto\ Serif). Pages loaded from then on use it. |
