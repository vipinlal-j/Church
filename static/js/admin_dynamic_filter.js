document.addEventListener('DOMContentLoaded', function () {
    const unitSelect = document.getElementById('id_unit');
    const houseSelect = document.getElementById('id_house');

    if (unitSelect && houseSelect) {
        // Save the initial house ID (used for pre-selection in "change" view)
        const initialHouseId = houseSelect.dataset.initialValue;

        // Clear the "House" dropdown on page load
        houseSelect.innerHTML = '<option value="">---------</option>';

        // Function to fetch and populate the houses
        function updateHouseDropdown(unitId, selectedHouseId = null) {
            houseSelect.innerHTML = '<option value="">---------</option>'; // Reset houses

            if (unitId) {
                const url = `/church-db/admin/get-houses/?unit_id=${unitId}`; // Fetch URL for houses

                fetch(url)
                    .then(response => {
                        if (!response.ok) {
                            throw new Error(`HTTP error! status: ${response.status}`);
                        }
                        return response.json();
                    })
                    .then(data => {
                        data.houses.forEach(house => {
                            const option = document.createElement('option');
                            option.value = house.id;
                            option.textContent = `${house.house_name} - Owner: ${house.father_name}`;
                            houseSelect.appendChild(option);

                            // Pre-select the house if it matches the selectedHouseId
                            if (house.id == selectedHouseId) {
                                option.selected = true;
                            }
                        });
                    })
                    .catch(error => console.error("Error fetching houses:", error));
            }
        }

        // Event listener for unit selection
        unitSelect.addEventListener('change', function () {
            const unitId = this.value;
            updateHouseDropdown(unitId);
        });

        // Trigger the dropdown update on page load (for the "change" view)
        if (unitSelect.value) {
            updateHouseDropdown(unitSelect.value, initialHouseId);
        }
    } else {
        console.error("Unit or House dropdown not found.");
    }
});
