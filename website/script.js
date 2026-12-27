
const game = {
    name: "Bzz",
    version: "1.0.0",
    latestUpdate: "Initial release!"
};

document.title = game.name + " - Official Game";

document.querySelector(".version").textContent =
    "Version " + game.version;

document.getElementById("update-text").textContent =
    "Version " + game.version + " - " +
    game.latestUpdate;
