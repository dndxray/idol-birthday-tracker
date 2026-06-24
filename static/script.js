const countrySelect =
document.getElementById("countrySelect");

const artistList =
document.getElementById("artistList");

async function loadArtists(country){

    const response =
    await fetch(
        `/artists?country=${encodeURIComponent(country)}`
    );

    const artists =
    await response.json();

    artistList.innerHTML = "";

    artists.forEach(artist => {

        artistList.innerHTML += `
            <div class="artist-card">
                <h3>${artist.name}</h3>
                <p>${artist.birth_date}</p>
            </div>
        `;
    });
}

countrySelect.addEventListener(
    "change",
    () => {
        loadArtists(countrySelect.value);
    }
);


const button =
document.querySelector("button");

button.addEventListener(
    "click",
    async () => {

        const email =
        document.querySelector(
            "input[type='email']"
        ).value;

        const country =
        document.getElementById(
            "countrySelect"
        ).value;

        const response =
        await fetch("/subscribe", {
            method: "POST",
            headers: {
                "Content-Type":
                "application/json"
            },
            body: JSON.stringify({
                email,
                country
            })
        });

        const result =
        await response.json();

        alert(result.message);
    }
);

loadArtists("Thailand");