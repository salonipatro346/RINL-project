async function predictAppliance() {

    const aggregatedPower =
        document.getElementById("aggregatedPower").value;

    const voltage =
        document.getElementById("voltage").value;

    const current =
        document.getElementById("current").value;

    const power =
        document.getElementById("power").value;


    // Check inputs
    if (!aggregatedPower || !voltage || !current || !power) {

        alert("Please enter all values.");

        return;
    }


    try {

        // Send data to Flask
        const response = await fetch(
            "http://127.0.0.1:5000/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    aggregated_power:
                        Number(aggregatedPower),

                    voltage:
                        Number(voltage),

                    current:
                        Number(current),

                    power:
                        Number(power)
                })
            }
        );


        // Check server response
        if (!response.ok) {

            throw new Error(
                "Server error: " + response.status
            );

        }


        // Get prediction result
        const result = await response.json();

        console.log("Prediction:", result);


        // ==========================================
        // SHOW APPLIANCE NAME
        // ==========================================

        document.getElementById(
            "predictionResult"
        ).textContent = result.appliance;


        // ==========================================
        // HIDE DESCRIPTION
        // ==========================================

        const description =
            document.getElementById(
                "predictionDescription"
            );

        if (description) {

            description.style.display = "none";

        }


        // ==========================================
        // SHOW CONFIDENCE
        // ==========================================

        document.getElementById(
            "confidenceResult"
        ).textContent =
            "Confidence: " +
            result.confidence +
            "%";


        // ==========================================
        // APPLIANCE EMOJI
        // ==========================================

        const applianceIcon =
            document.getElementById(
                "applianceIcon"
            );


        const appliance =
            String(result.appliance)
                .toLowerCase()
                .trim();


        let emoji = "🔌";


        // TV
        if (
            appliance.includes("tv") ||
            appliance.includes("television")
        ) {

            emoji = "📺";

        }


        // Microwave Oven
        else if (
            appliance.includes("microwave") ||
            appliance.includes("oven")
        ) {

            emoji = "📡";

        }


        // Refrigerator
        else if (
            appliance.includes("refrigerator") ||
            appliance.includes("fridge")
        ) {

            emoji = "❄️";

        }


        // Vacuum Cleaner
        else if (
            appliance.includes("vacuum")
        ) {

            emoji = "🧹";

        }


        // 6 Ton AC / Air Conditioner
        else if (
            appliance.includes("6 ton") ||
            appliance.includes("air conditioner") ||
            appliance.includes("air-conditioner") ||
            appliance === "ac" ||
            appliance.includes(" ac")
        ) {

            emoji = "❄️";

        }


        // Iron
        else if (
            appliance.includes("iron")
        ) {

            emoji = "🔥";

        }


        // Electric Kettle
        else if (
            appliance.includes("kettle")
        ) {

            emoji = "☕";

        }


        // Hair Dryer
        else if (
            appliance.includes("hair")
        ) {

            emoji = "💨";

        }


        // Toaster
        else if (
            appliance.includes("toaster")
        ) {

            emoji = "🍞";

        }


        // Washing Machine
        else if (
            appliance.includes("washing") ||
            appliance.includes("washer")
        ) {

            emoji = "🧺";

        }


        // Coffee Machine
        else if (
            appliance.includes("coffee")
        ) {

            emoji = "☕";

        }


        // Desktop Computer
        else if (
            appliance.includes("desktop") ||
            appliance.includes("computer")
        ) {

            emoji = "🖥️";

        }


        // ==========================================
        // DISPLAY EMOJI
        // ==========================================

        applianceIcon.textContent = emoji;


        console.log(
            "Appliance:",
            result.appliance,
            "Emoji:",
            emoji
        );


    } catch (error) {

        console.error(
            "Prediction Error:",
            error
        );

        alert(
            "Prediction failed. Make sure Flask is running."
        );

    }

}