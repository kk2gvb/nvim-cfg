vim.lsp.enable({
  "clangd",
  "gopls",
  "lua_ls",
  "elp",
  "vue_ls",
  "vtsls",
  "ocamllsp",
  "pyright",
  "nixd"
})
vim.lsp.config("pyright", {
  cmd = { "pyright-langserver", "--stdio" },
  filetypes = { "python" },
  root_markers = {
    "pyproject.toml",
    "setup.py",
    "requirements.txt",
    ".git",
  },
})

vim.lsp.config("nixd", {
  cmd = { "nixd" },
  filetypes = { "nix" },
  root_markers = { "flake.nix", ".git" },
})
