document.addEventListener('DOMContentLoaded', function () {
    const unitSelect = document.getElementById('id_father_unit');
    const houseSelect = document.getElementById('id_father_house');
    const fatherSelect = document.getElementById('id_father');
    const fatherfatherSelect = document.getElementById('id_fathers_father');
    const fathermotherSelect = document.getElementById('id_fathers_mother');
    const motherUnitSelect = document.getElementById('id_mother_unit');
    const motherHouseSelect = document.getElementById('id_mother_house');
    const motherSelect = document.getElementById('id_mother');
    const motherfatherSelect = document.getElementById('id_mothers_father');
    const mothermotherSelect = document.getElementById('id_mothers_mother');

    // Utility function to update a dropdown
    function updateDropdown(selectElement, data, placeholder = '---------') {
        selectElement.innerHTML = `<option value="">${placeholder}</option>`;
        data.forEach(item => {
            const option = document.createElement('option');
            option.value = item.id; // Use the ID as the value
            option.textContent = item.name || "Unnamed"; // Use the name as display text
            selectElement.appendChild(option);
        });
    }

    // Fetch houses based on the selected unit for Father's details
    if (unitSelect) {
        unitSelect.addEventListener('change', function () {
            const unitId = this.value;

            if (houseSelect) {
                // Clear the house dropdown before fetching new data
                houseSelect.innerHTML = '<option value="">Select a house</option>';

                if (unitId) {
                    const url = `/church-db/admin/get-houses/?unit_id=${unitId}`;
                    fetch(url)
                        .then(response => response.json())
                        .then(data => {
                            data.houses.forEach(house => {
                                const option = document.createElement('option');
                                option.value = house.id;
                                option.textContent = `${house.house_name} - (${house.father_name || "Unnamed"})`;
                                houseSelect.appendChild(option);
                            });
                        })
                        .catch(error => console.error("Error fetching houses:", error));
                }
            }
        });
    }

    // Update house dropdown when unit is selected (Mother's Unit)
    if (motherUnitSelect) {
        motherUnitSelect.addEventListener('change', function () {
            const unitId = this.value;

            if (motherHouseSelect) {
                // Clear the house dropdown before fetching new data
                motherHouseSelect.innerHTML = '<option value="">Select a house</option>';

                if (unitId) {
                    const url = `/church-db/admin/get-houses/?unit_id=${unitId}`;
                    fetch(url)
                        .then(response => response.json())
                        .then(data => {
                            data.houses.forEach(house => {
                                const option = document.createElement('option');
                                option.value = house.id;
                                option.textContent = `${house.house_name} - (${house.father_name || "Unnamed"})`;
                                motherHouseSelect.appendChild(option); // Make sure it's motherHouseSelect here
                            });
                        })
                        .catch(error => console.error("Error fetching houses:", error));
                }
            }
        });
    }

    // Fetch family details (father, mother, grandfather, grandmother) based on the selected house
    if (houseSelect) {
        houseSelect.addEventListener('change', function () {
            const houseId = this.value;

            // Clear the previous options in the family dropdowns
            updateDropdown(fatherSelect, [], 'Select a father');
            updateDropdown(fatherfatherSelect, [], 'Select a grandfather');
            updateDropdown(fathermotherSelect, [], 'Select a grandmother');

            if (houseId) {
                const url = `/church-db/admin/get-house-details/?house_id=${houseId}`;
                fetch(url)
                    .then(response => response.json())
                    .then(data => {
                        const results = data.results || {};

                        // Update father, mother, grandfather, grandmother dropdowns
                        if (results.father && results.father.length > 0) {
                            updateDropdown(fatherSelect, results.father, 'Select a father');
                        }
                        if (results.grandfather) {
                            updateDropdown(fatherfatherSelect, [{ id: results.grandfather.id, name: results.grandfather.name }], 'Select a grandfather');
                        }
                        if (results.grandmother) {
                            updateDropdown(fathermotherSelect, [{ id: results.grandmother.id, name: results.grandmother.name }], 'Select a grandmother');
                        }
                    })
                    .catch(error => console.error("Error fetching family details:", error));
            }
        });
    }

    // Fetch family details (mother, grandfather, grandmother) based on the selected mother's house
    if (motherHouseSelect) {
        motherHouseSelect.addEventListener('change', function () {
            const houseId = this.value;

            // Clear the previous options in the family dropdowns
            updateDropdown(motherSelect, [], 'Select a mother');
            updateDropdown(motherfatherSelect, [], 'Select a grandfather');
            updateDropdown(mothermotherSelect, [], 'Select a grandmother');

            if (houseId) {
                const url = `/church-db/admin/get-house-details/?house_id=${houseId}`;
                fetch(url)
                    .then(response => response.json())
                    .then(data => {
                        const results = data.results || {};

                        // Update mother, grandfather, grandmother dropdowns
                        if (results.mother && results.mother.length > 0) {
                            updateDropdown(motherSelect, results.mother, 'Select a father');
                        }
                        if (results.grandfather) {
                            updateDropdown(motherfatherSelect, [{ id: results.grandfather.id, name: results.grandfather.name }], 'Select a grandfather');
                        }
                        if (results.grandmother) {
                            updateDropdown(mothermotherSelect, [{ id: results.grandmother.id, name: results.grandmother.name }], 'Select a grandmother');
                        }
                    })
                    .catch(error => console.error("Error fetching family details:", error));
            }
        });
    }
});
