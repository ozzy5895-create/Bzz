
const game = {
    name: "Bzz",
    version: "1.0.1",
    latestUpdate: "Firebase player accounts and saved game progress!"
};

document.title = game.name + " - Official Game";

document.querySelector(".version").textContent =
    "Version " + game.version;

document.getElementById("update-text").textContent =
    "Version " + game.version + " - " +
    game.latestUpdate;
