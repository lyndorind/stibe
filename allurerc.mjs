export default {
    name: "STIBE REST API Test Report",
    output: "./allure-report",
    plugins: {
        awesome: {
            options: {
                singleFile: true,
                reportLanguage: "en",
            },
        },
    },
};