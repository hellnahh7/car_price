document.getElementById("predictionForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    // Get current year
    const currentYear = new Date().getFullYear();

    // Get manufacturing year
    const year = parseInt(document.getElementById("year").value);

    // Calculate age
    const age = currentYear - year;

    // Create JSON data
    const data = {

        km_driven: parseInt(document.getElementById("km_driven").value),

        Age: age,

        fuel: document.getElementById("fuel").value,

        seller_type: document.getElementById("seller_type").value,

        transmission: document.getElementById("transmission").value,

        owner: document.getElementById("owner").value

    };

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        if (result.predicted_price !== undefined) {

            document.getElementById("price").innerHTML =
                "₹ " + result.predicted_price.toLocaleString("en-IN");

        } else {

            document.getElementById("price").innerHTML =
                "Error: " + result.error;

        }

    } catch (error) {

        document.getElementById("price").innerHTML =
            "Server Error";

        console.log(error);

    }

});

