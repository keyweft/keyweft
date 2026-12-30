<!-- Generated from keyweft's source for each release. Do not edit. -->
# Keys and commands

The keys keyweft starts with; `:help` in keyweft shows yours, your own mappings included.

## In normal mode

| Keys | Runs |
|---|---|
| `<Space>` | `activate-focused space` |
| `/` | `cmd-set-text /` |
| `:` | `cmd-set-text :` |
| `;i` | `hint images menu` |
| `;m` | `hint links menu` |
| `;s` | `hint boxes` |
| `;t` | `hint links title` |
| `;y` | `hint links yank` |
| `?` | `cmd-set-text ?` |
| `F` | `hint links tab` |
| `G` | `scroll-to bottom` |
| `H` | `back` |
| `J` | `tab-next` |
| `K` | `tab-prev` |
| `L` | `forward` |
| `M` | `bookmark-edit` |
| `N` | `search-prev` |
| `O` | `cmd-set-text :open -t ` |
| `P` | `open-clipboard -t` |
| `V` | `visual line` |
| `<C-b>` | `scroll-page -1` |
| `<C-c>` | `stop` |
| `d` | `tab-close` |
| `<C-d>` | `scroll-page 0.5` |
| `f` | `hint links` |
| `<C-f>` | `scroll-page 1` |
| `gT` | `tab-prev` |
| `gb` | `cmd-set-text :bookmark-open ` |
| `gg` | `scroll-to top` |
| `gi` | `focus-input` |
| `gm` | `extension menu` |
| `go` | `cmd-set-text-url :open ` (not available yet) |
| `gt` | `tab-next` |
| `gw` | `cmd-set-text :workspace ` |
| `h` | `scroll left` |
| `i` | `mode-enter insert` |
| `j` | `scroll down` |
| `k` | `scroll up` |
| `l` | `scroll right` |
| `n` | `search-next` |
| `o` | `cmd-set-text :open ` |
| `p` | `open-clipboard` |
| `r` | `reload` |
| `u` | `undo` |
| `<C-u>` | `scroll-page -0.5` |
| `v` | `visual char` |
| `<C-v>` | `mode-enter passthrough` |
| `<C-w>+` | `pane-resize height 1` |
| `<C-w>-` | `pane-resize height -1` |
| `<C-w><lt>` | `pane-resize width -1` |
| `<C-w>=` | `pane-equalize` |
| `<C-w><gt>` | `pane-resize width 1` |
| `<C-w>h` | `pane-focus left` |
| `<C-w>j` | `pane-focus down` |
| `<C-w>k` | `pane-focus up` |
| `<C-w>l` | `pane-focus right` |
| `<C-w>o` | `pane-only` |
| `<C-w>q` | `pane-close` |
| `<C-w>s` | `split` |
| `<C-w>v` | `vsplit` |
| `yt` | `yank title` |
| `yy` | `yank url` |
| `<Esc>` | `clear-messages` |
| `<CR>` | `activate-focused` |
| `<Tab>` | `focus-next` |
| `<S-Tab>` | `focus-prev` |

## In insert mode

| Keys | Runs |
|---|---|
| `<C-e>` | `edit-external` |
| `<Esc>` | `mode-leave` |

## In visual mode

| Keys | Runs |
|---|---|
| `$` | `caret line-end` |
| `0` | `caret line-start` |
| `G` | `caret bottom` |
| `V` | `visual line` |
| `b` | `caret word-prev` |
| `<C-c>` | `yank selection` |
| `e` | `caret word-end` |
| `gg` | `caret top` |
| `h` | `caret left` |
| `j` | `caret down` |
| `k` | `caret up` |
| `l` | `caret right` |
| `m` | `extension menu` |
| `o` | `caret swap` |
| `v` | `visual char` |
| `w` | `caret word-next` |
| `y` | `yank selection` |
| `<Esc>` | `mode-leave` |

## In passthrough mode

| Keys | Runs |
|---|---|
| `<S-Esc>` | `mode-leave` |

## Commands

| Command | What it does |
|---|---|
| `:activate-focused [space]` | Press Enter, or with space the space bar, on the link, button, checkbox or summary that has the focus. |
| `:back [count]` | Go back in this tab's history; a count goes back that many pages. |
| `:bookmark-add [-f folder/sub] [-k keyword] [-t title] [-u url] [tags \| -]` | Bookmark this page, or the -u address, with a folder, keyword, title and tags if given; an existing bookmark gets only the parts given, and bookmark-add! sets all of them. |
| `:bookmark-del [words]` | Delete the bookmark that matches the words, or this page's. |
| `:bookmark-edit` | Open the command line to change this page's bookmark. |
| `:bookmark-export[!] <file>` | Write every bookmark to a file other browsers import (HTML); ! writes over a file that exists. |
| `:bookmark-import <file>` | Add the bookmarks from a file another browser exported (HTML). |
| `:bookmark-open [-t] [words or keyword search]` | Open the bookmark that best matches the words, or a keyword search; alone, the bookmarks page. |
| `:caret left\|right\|up\|down\|word-next\|word-prev\|word-end\|line-start\|line-end\|top\|bottom\|swap` | In visual mode, move the moving end of the selection by characters, laid-out lines, words or to the page's ends; a count moves that many times. swap makes the other end the one that moves. |
| `:clear-messages` | Close the popover or modal dialog shown last in the page, if one is open that Esc closes; else clear the message on the status bar and the search highlighting. |
| `:cmap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in the command line to keys they type (mappings in them apply) or to a &lt;Cmd>command&lt;CR>; with keys alone, show what they do. |
| `:cmapclear` | Remove every mapping in the command line, back to keyweft's own bindings. |
| `:cmd-set-text <text>` | Open the command line with this text typed in. |
| `:cnoremap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in the command line to keys they type as keyweft's own bindings, or to a &lt;Cmd>command&lt;CR>. |
| `:console` | Open this tab's console in a new tab: what its pages' scripts wrote to their console and the errors nothing caught, with the script and line, what their Content Security Policy refused, and what js ran. |
| `:cookies [clear] [site] \| cookies new-key` | List the cookies a site keeps in this profile, by name, or with clear remove them and what its pages stored (localStorage and sessionStorage). The site is the shown page's unless named (example.org, or a URL). new-key is for a cookie key that can't be had any more: it says what would be lost, and cookies! new-key removes the saved cookies and starts a new key. |
| `:cunmap <keys>` | Remove a mapping in the command line; a key keyweft binds gets its own binding back. |
| `:edit-external` | Edit the field you are typing in with the program the editor option names; the field takes your text when you close it. The page stays usable meanwhile. edit-external! stops waiting for the editors open on this tab's fields and deletes their files. |
| `:extension load <path> \| install <file.crx\|file.xpi\|store address\|id> \| update [name] \| popup\|options\|sidepanel\|on\|off\|remove <name> \| access click\|sites\|all <name> \| withdraw\|allow <site> <name> \| menu` | Load an extension from a folder, or a user style (.user.css) or user script (.user.js) file. install checks a packed extension's signature (a Chrome .crx, or a Firefox .xpi signed by Mozilla) and unpacks it into the profile, where it stays and runs each time the profile opens; installing a newer version of it updates it, and an older one is refused. install also takes a Chrome Web Store or addons.mozilla.org address, a Chrome extension's id, or an add-on's slug or GUID, and downloads it from the store; extensions installed from a store are checked for updates every few hours (set noextension-updates turns that off), and update checks now, for all of them or the one named. The first time, and when a new version asks for more, it shows what the extension may do and waits for y or Enter to turn it on, n or &lt;Esc> to leave it off; the profile keeps the answer. on, off and remove turn a known extension on or off, or forget it with what it kept. access says where it may use its access to sites: click (only on a tab where you show its popup or pick its menu item), sites (only the sites you allow) or all; withdraw takes a site (example.org, with its subdomains) back from it, and allow gives it back or adds it to the sites. Pages it already runs on keep its content scripts until they load again. popup shows a loaded extension's popup over the page, at the status bar, until &lt;Esc> or a command that moves to another tab or pane; options opens its options page in a tab; sidepanel opens its side panel in a pane beside the page. The name is the extension's name or id; map a key to it to have one at hand. menu lists the loaded extensions' menu items for the page, or for the text selected in visual mode, to pick one by its label (hint links menu and hint images menu list them for a link or an image). Showing a popup or picking an item lets an extension with activeTab use the tab until it leaves the site. |
| `:extensions` | List the extensions this profile knows, with their version, whether they are on, and what they may do. Type an extension's label for what you can do with it: turn it on or off, remove it, choose where it may use its access to sites, or take a site back from it. |
| `:feed-keys <keys>` | Type keys as if pressed, with mappings applied; feed-keys! types them without mappings. |
| `:focus-input` | Put the caret in the first field in view and type in it (insert mode). |
| `:focus-next` | Move the page's focus to the next link, button or field, as Tab does in a page. A field starts insert mode. |
| `:focus-prev` | Move the page's focus to the link, button or field before, as Shift-Tab does in a page. |
| `:forward [count]` | Go forward in this tab's history; a count goes forward that many pages. |
| `:help [command or option]` | Open this page; with a command or option, go to its entry. |
| `:hint links [tab\|yank\|menu\|title] \| hint boxes \| hint images menu` | Label the links in view; type a label to follow it, open it in a new tab or copy its address. Following also labels form controls: a label ticks a checkbox, picks a radio button or lists a menu's options to pick from. hint boxes labels the boxes in view that scroll on their own, and the page: the one picked is what the scroll keys move until you click. title labels what in view has a title and shows the one picked, telling the page nothing. menu lists the loaded extensions' menu items for the link picked, and hint images menu for the image picked, to pick one by its label. |
| `:imap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in insert mode to keys they type (mappings in them apply) or to a &lt;Cmd>command&lt;CR>; with keys alone, show what they do. |
| `:imapclear` | Remove every mapping in insert mode, back to keyweft's own bindings. |
| `:inoremap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in insert mode to keys they type as keyweft's own bindings, or to a &lt;Cmd>command&lt;CR>. |
| `:iunmap <keys>` | Remove a mapping in insert mode; a key keyweft binds gets its own binding back. |
| `:js <code>` | With set devtools, run JavaScript in the shown page's world, as its own scripts would, and show what it comes to; the console keeps both. |
| `:map <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in normal and visual mode to keys they type (mappings in them apply) or to a &lt;Cmd>command&lt;CR>; with keys alone, show what they do. |
| `:mapclear` | Remove every mapping in normal and visual mode, back to keyweft's own bindings. |
| `:mode-enter normal\|insert\|visual\|command\|hint\|passthrough` | Switch to a mode, as a key binding would. |
| `:mode-leave` | Go back to normal mode. |
| `:nmap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in normal mode to keys they type (mappings in them apply) or to a &lt;Cmd>command&lt;CR>; with keys alone, show what they do. |
| `:nmapclear` | Remove every mapping in normal mode, back to keyweft's own bindings. |
| `:nnoremap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in normal mode to keys they type as keyweft's own bindings, or to a &lt;Cmd>command&lt;CR>. |
| `:noremap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in normal and visual mode to keys they type as keyweft's own bindings, or to a &lt;Cmd>command&lt;CR>. |
| `:nunmap <keys>` | Remove a mapping in normal mode; a key keyweft binds gets its own binding back. |
| `:open [-t] <url or path>` | Open a web address, a file or a bookmark keyword search in this tab; -t opens it in a new tab. open! loads a plain http address without trying HTTPS first, and lets the tab load that host so until it closes. |
| `:open-clipboard [-t]` | Open the clipboard's text: a web address (example.org works without https://), a file or a bookmark keyword search. -t opens it in a new tab. |
| `:pane-close` | Close this pane; its tab stays open. |
| `:pane-equalize` | Make the panes the same size. |
| `:pane-focus left\|down\|up\|right` | Move to the pane on the left, below, above or on the right. |
| `:pane-only` | Close every pane but this one. |
| `:pane-resize width\|height [+\|-]N` | Make this pane wider or taller by N steps, or narrower or shorter by -N; a count multiplies N. |
| `:pin` | Pin this tab, or unpin it: pinned tabs stay at the start and don't close by accident. |
| `:profile[!] <name>` | Open another profile in its own window; profile! makes it first if it doesn't exist. |
| `:profiles` | List the profiles. |
| `:quit` | Close keyweft. The session is saved and comes back next time. |
| `:reload` | Load the page again. A page that answered a form sent with POST needs reload!, which sends the form again. |
| `:renderer-kill` | Stop the renderer of the shown page, such as one that isn't answering. Every tab of its site shows that it stopped; r loads a tab again. |
| `:renderers` | List the renderer processes: one for each site with pages open. |
| `:scroll up\|down\|left\|right` | Scroll a line up, down, left or right; a count scrolls that many. A box that scrolls on its own moves first when keys scroll it (see hint boxes). |
| `:scroll-page <pages, e.g. 0.5 or -1>` | Scroll by a share of the page's height: 0.5 is half a page down, -1 a whole page up. In a box that scrolls on its own, the box moves by its own height instead, when it is the one keys scroll (see hint boxes). |
| `:scroll-to top\|bottom` | Go to the top or the bottom of the page, or of the box that scrolls on its own when keys scroll one (see hint boxes). |
| `:search [text]` | Find text in the page, forward; alone, search for the last text again. |
| `:search-back [text]` | Find text in the page, backward; alone, search for the last text again. |
| `:search-clear` | Stop highlighting the last search's matches. |
| `:search-next [count]` | Go to the next match of the last search; a count skips that many. |
| `:search-prev [count]` | Go to the previous match of the last search; a count skips that many. |
| `:set [name[=value] \| name? \| noname \| name! \| name& \| all] ...` | Show or change options: see the options below. |
| `:setlocal [name \| noname \| name! \| name& \| name?]` | Set an option for the shown page's site only, kept in the profile; name& follows set again. Alone it lists the sites with options of their own. Only images can be set this way. |
| `:source [file]` | Run the commands in a file, keyweftrc if none is named. |
| `:split [target]` | Split the pane in two, one above the other, showing this tab or the target. |
| `:stop` | Stop loading the page. |
| `:tab-close` | Close this tab. A pinned tab needs tab-close!. |
| `:tab-move [N\|+N\|-N]` | Move this tab after tab N (0 puts it first), N places right (+N) or left (-N); alone, to the end. |
| `:tab-next [number]` | Show the next tab; with a number, show that tab. |
| `:tab-open [url or path]` | Open a new tab, with an address, file or keyword search, or blank. |
| `:tab-prev [count]` | Show the previous tab; a count goes back that many. |
| `:undo` | Open the tab closed last again. |
| `:unmap <keys>` | Remove a mapping in normal and visual mode; a key keyweft binds gets its own binding back. |
| `:visual char\|line` | Select text with the keyboard, starting at the first word in view: by characters, or by whole lines. In visual mode, switch between the two, or leave it when it is already that kind. |
| `:vmap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in visual mode to keys they type (mappings in them apply) or to a &lt;Cmd>command&lt;CR>; with keys alone, show what they do. |
| `:vmapclear` | Remove every mapping in visual mode, back to keyweft's own bindings. |
| `:vnoremap <keys> [keys it types \| <Cmd>command<CR>]` | Bind keys in visual mode to keys they type as keyweft's own bindings, or to a &lt;Cmd>command&lt;CR>. |
| `:vsplit [target]` | Split the pane in two, side by side, showing this tab or the target. |
| `:vunmap <keys>` | Remove a mapping in visual mode; a key keyweft binds gets its own binding back. |
| `:workspace [name]` | Show another workspace, making it if it doesn't exist; alone, list them. workspace! renames this one. |
| `:workspace-close [name]` | Close a workspace and its tabs, this one if none is named. Alone it only says what would close; workspace-close! closes it. |
| `:yank [url\|title\|selection]` | Copy to the clipboard the page's address (the default), its title, or the text selected in visual mode, which it then leaves. |
