export default [
  {
    files: ["**/*.js"],
    languageOptions: { ecmaVersion: 2024, sourceType: "module" },
    rules: {
      "no-unsued-vars": "error",
      "prefer-const": "error",
    },
  },
];
