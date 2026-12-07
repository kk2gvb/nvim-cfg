from pathlib import Path
import re

# Restore native Vim mappings
p = Path("lua/keymap.lua")
s = p.read_text()

patterns = [
    r'^map\(\{ "n", "x" \}, "(j|k|<Down>|<Up>)".*$',
    r'^vim\.keymap\.set\("n", "(q|H|L)", "<Nop>".*$',
    r'^map\("n", "(<S-tab>|<tab>)".*$',
    r'^map\("n", "<C-(Up|Down|Left|Right)>".*$',
    r'^map\("n", "<C-[hjkl]>".*$',
]

for pattern in patterns:
    s = re.sub(pattern + r"\n?", "", s, flags=re.MULTILINE)

p.write_text(s)

# Fix multicursor mappings and Undotree conflict
p = Path("lua/plugins/editor.lua")
s = p.read_text()

for old, new in {
    '"<C-Up>"': '"<leader>mk"',
    '"<C-Down>"': '"<leader>mj"',
    '"<C-n>"': '"<leader>mn"',
    '"<C-p>"': '"<leader>mp"',
    '"<C-q>"': '"<leader>mt"',
    '"<Leader>ut", "<Cmd>Undotree': 
        '"<Leader>uu", "<Cmd>Undotree',
    'branch = "1.0"': 'version = "1.0"',
}.items():
    s = s.replace(old, new)

p.write_text(s)

# Restore native Vim motions
p = Path("lua/plugins/coding.lua")
s = p.read_text()

s = s.replace(
    'map("n", "gs", function()',
    'map("n", "<leader>cj", function()'
)

motions = {
    "]m": "]f",
    "[m": "[f",
    "]]": "]k",
    "[[": "[k",
    "]M": "]F",
    "[M": "[F",
    "][": "]K",
    "[]": "[K",
}

for old, new in motions.items():
    s = s.replace(
        f'map({{ "n", "x", "o" }}, "{old}",',
        f'map({{ "n", "x", "o" }}, "{new}",'
    )

p.write_text(s)

# Resolve Git conflicts
p = Path("lua/plugins/git.lua")
s = p.read_text()

s = s.replace(
    '"<Leader>gS", gitsigns.stage_buffer',
    '"<Leader>gB", gitsigns.stage_buffer'
)

s = s.replace(
    '"<Leader>gs", "<Cmd>CodeDiff<CR>"',
    '"<Leader>gS", "<Cmd>CodeDiff<CR>"'
)

s = s.replace(
    "map('n', '<leader>gd', function()",
    "map('n', '<leader>gD', function()"
)

p.write_text(s)

# Fix OCaml LSP executable and arguments
p = Path("lsp/ocamllsp.lua")
s = p.read_text()

s = s.replace(
    "{ 'ocamllsp --prefer-dot-merlin' }",
    "{ 'ocamllsp', '--prefer-dot-merlin' }"
)

p.write_text(s)

print("Configuration updated.")

