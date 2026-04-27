// @ts-check
import withNuxt from './.nuxt/eslint.config.mjs'

export default withNuxt(
  {
    rules: {
      // Allow try/catch/finally on separate lines (1tbs style)
      'style/brace-style': ['error', '1tbs', { allowSingleLine: false }]
    }
  }
)
