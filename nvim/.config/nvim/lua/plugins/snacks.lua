return {
  {
    "folke/snacks.nvim",
    opts = {
      picker = {
        sources = {
          files = {
            hidden = true, -- Show hidden/dotfiles
          },
          explorer = {
            hidden = true, -- Show hidden/dotfiles in the sidebar explorer
            -- ignored = true, -- also show gitignored files
          },
        },
      },
    },
  },
}
