document.addEventListener("DOMContentLoaded", function () {

    // =====================================
    // SELECT HTML ELEMENTS
    // =====================================

    const locationButton = document.getElementById("detectLocation");
    const locationStatus = document.getElementById("locationStatus");
    const searchForm = document.getElementById("nearbySearchForm");
    const searchInput = document.getElementById("serviceSearch");
    const resultCount = document.getElementById("resultCount");
    const resultsContainer = document.getElementById("nearbyResults");
    const filterButtons = document.querySelectorAll(".filter-button");

    const searchButton = searchForm.querySelector(
        'button[type="submit"]'
    );

    let userLatitude = null;
    let userLongitude = null;
    let selectedCategory = "all";


    // =====================================
    // DETECT USER LOCATION
    // =====================================

    locationButton.addEventListener("click", function () {

        if (!navigator.geolocation) {

            locationStatus.textContent =
                "Your browser does not support location services.";

            return;
        }

        locationButton.disabled = true;

        locationStatus.textContent =
            "Detecting your location...";

        navigator.geolocation.getCurrentPosition(

            function (position) {

                userLatitude = position.coords.latitude;
                userLongitude = position.coords.longitude;

                const accuracy =
                    Math.round(position.coords.accuracy);

                if (accuracy > 500) {

                    locationStatus.textContent =
                        `Approximate location detected. Accuracy: ${accuracy} metres. Please verify your location.`;

                } else {

                    locationStatus.textContent =
                        `Location detected. Accuracy: ${accuracy} metres.`;

                }

                locationButton.textContent =
                    "Refresh Location";

                locationButton.disabled = false;

            },

            function (error) {

                userLatitude = null;
                userLongitude = null;

                if (error.code === 1) {

                    locationStatus.textContent =
                        "Location permission denied.";

                } else if (error.code === 2) {

                    locationStatus.textContent =
                        "Location is currently unavailable.";

                } else {

                    locationStatus.textContent =
                        "Location detection timed out.";

                }

                locationButton.disabled = false;

            },

            {
                enableHighAccuracy: true,
                timeout: 15000,
                maximumAge: 0
            }

        );

    });


    // =====================================
    // CATEGORY FILTERS
    // =====================================

    filterButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            filterButtons.forEach(function (item) {

                item.classList.remove("active");

            });

            button.classList.add("active");

            selectedCategory = button.dataset.category;

        });

    });


    // =====================================
    // SEARCH EMERGENCY SERVICES
    // =====================================

    searchForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        if (userLatitude === null || userLongitude === null) {

            resultCount.textContent =
                "Please detect your current location first.";

            return;
        }

        searchButton.disabled = true;

        resultCount.textContent =
            "Searching nearby emergency services...";

        resultsContainer.replaceChildren();

        const formData = new FormData(searchForm);

        formData.set("latitude", userLatitude);
        formData.set("longitude", userLongitude);
        formData.set("category", selectedCategory);
        formData.set("keyword", searchInput.value.trim());

        try {

            const response = await fetch(searchForm.action, {

                method: "POST",
                body: formData,
                credentials: "same-origin"

            });

            if (response.redirected) {

                window.location.href = response.url;

                return;
            }

            const data = await response.json();

            if (!response.ok) {

                throw new Error(
                    data.error || "Unable to retrieve services."
                );

            }

            displayResults(data.services);

        } catch (error) {

            resultCount.textContent =
                "Search could not be completed.";

            showEmptyMessage(
                error.message || "Please try again later."
            );

        } finally {

            searchButton.disabled = false;

        }

    });


    // =====================================
    // DISPLAY SEARCH RESULTS
    // =====================================

    function displayResults(services) {

        resultsContainer.replaceChildren();

        resultCount.textContent =
            `${services.length} nearby services found.`;

        if (services.length === 0) {

            showEmptyMessage(
                "No matching emergency services were found within 5 km."
            );

            return;
        }

        services.forEach(function (service) {

            // Create service card

            const card = document.createElement("article");

            card.className = "service-card";


            // Service category

            const category = document.createElement("span");

            category.className = "service-category";

            category.textContent = service.category;


            // Service name

            const name = document.createElement("h3");

            name.textContent = service.name;


            // Distance

            const distance = document.createElement("p");

            distance.className = "service-distance";

            distance.textContent =
                `${service.distance} km away (approx.)`;


            // Address

            const address = document.createElement("p");

            address.className = "service-information";

            address.textContent =
                service.address || "Address unavailable";


            // Phone number

            const phone = document.createElement("p");

            phone.className = "service-information";

            phone.textContent =
                service.phone || "Phone number unavailable";


            // Action buttons

            const actions = document.createElement("div");

            actions.className = "service-actions";


            // =====================================
            // CALL BUTTON
            // =====================================

            if (service.phone) {

                const phoneNumber = service.phone
                    .split(";")[0]
                    .replace(/[\s()-]/g, "");

                if (/^\+?[0-9]{7,15}$/.test(phoneNumber)) {

                    const callButton =
                        document.createElement("a");

                    callButton.href = `tel:${phoneNumber}`;

                    callButton.className = "service-call";

                    callButton.textContent = "Call";

                    actions.appendChild(callButton);

                }

            }


            // =====================================
            // WEBSITE BUTTON
            // =====================================

            if (service.website) {

                try {

                    const websiteURL =
                        new URL(service.website);

                    if (
                        websiteURL.protocol === "https:" ||
                        websiteURL.protocol === "http:"
                    ) {

                        const websiteButton =
                            document.createElement("a");

                        websiteButton.href = websiteURL.href;

                        websiteButton.target = "_blank";

                        websiteButton.rel =
                            "noopener noreferrer";

                        websiteButton.className =
                            "service-website";

                        websiteButton.textContent = "Website";

                        actions.appendChild(websiteButton);

                    }

                } catch (error) {

                    // Ignore invalid website addresses

                }

            }


            // =====================================
            // GOOGLE MAPS DIRECTIONS
            // =====================================

            const directionsButton =
                document.createElement("a");

            const destination =
                `${service.latitude},${service.longitude}`;

            directionsButton.href =
                "https://www.google.com/maps/dir/?api=1" +
                "&destination=" +
                encodeURIComponent(destination);

            directionsButton.target = "_blank";

            directionsButton.rel =
                "noopener noreferrer";

            directionsButton.className =
                "service-directions";

            directionsButton.textContent =
                "Get Directions";

            actions.appendChild(directionsButton);


            // Add information to service card

            card.appendChild(category);
            card.appendChild(name);
            card.appendChild(distance);
            card.appendChild(address);
            card.appendChild(phone);
            card.appendChild(actions);

            resultsContainer.appendChild(card);

        });

    }


    // =====================================
    // EMPTY OR ERROR MESSAGE
    // =====================================

    function showEmptyMessage(message) {

        resultsContainer.replaceChildren();

        const container = document.createElement("div");

        container.className = "nearby-empty";

        const paragraph = document.createElement("p");

        paragraph.textContent = message;

        container.appendChild(paragraph);

        resultsContainer.appendChild(container);

    }


    // =====================================
    // MANUAL LOCATION SEARCH
    // =====================================

    const manualLocation =
        document.getElementById("manualLocation");

    const hospitalButton =
        document.getElementById("findHospitals");

    const policeButton =
        document.getElementById("findPolice");

    const manualStatus =
        document.getElementById("manualLocationStatus");


    if (
        manualLocation &&
        hospitalButton &&
        policeButton &&
        manualStatus
    ) {

        // Generate Google Maps search URL

        function searchOnMaps(category) {

            const location =
                manualLocation.value.trim();

            if (!location) {

                manualStatus.textContent =
                    "Please enter your city or area first.";

                manualLocation.focus();

                return;
            }

            manualStatus.textContent = "";

            const query =
                `${category} near ${location}`;

            const mapsURL =
                "https://www.google.com/maps/search/?api=1&query=" +
                encodeURIComponent(query);

            window.open(
                mapsURL,
                "_blank",
                "noopener,noreferrer"
            );

        }


        // Find nearby hospitals

        hospitalButton.addEventListener("click", function () {

            searchOnMaps("hospitals");

        });


        // Find nearby police stations

        policeButton.addEventListener("click", function () {

            searchOnMaps("police stations");

        });

    }

});