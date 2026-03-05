const groomparishSelect = document.getElementById('groomparish');
const groomotherParishFields = document.getElementById('groomotherParishFields');
const groomcurrentParishFields = document.getElementById('groomcurrentParishFields'); 

groomparishSelect.addEventListener('change', () => {
  if (groomparishSelect.value === 'other') {
    groomotherParishFields.style.display = 'block';
    groomcurrentParishFields.style.display = 'none'; 
  } else if (groomparishSelect.value === 'current') {
    groomotherParishFields.style.display = 'none';
    groomcurrentParishFields.style.display = 'block'; 
  } else {
    groomotherParishFields.style.display = 'none';
    groomcurrentParishFields.style.display = 'none'; 
  }
});
const brideparishSelect = document.getElementById('brideparish');
const brideotherParishFields = document.getElementById('brideotherParishFields');
const bridecurrentParishFields = document.getElementById('bridecurrentParishFields'); 

brideparishSelect.addEventListener('change', () => {
if (brideparishSelect.value === 'other') {
  brideotherParishFields.style.display = 'block';
  bridecurrentParishFields.style.display = 'none'; 
} else if (brideparishSelect.value === 'current') {
  brideotherParishFields.style.display = 'none';
  bridecurrentParishFields.style.display = 'block'; 
} else {
  brideotherParishFields.style.display = 'none';
  bridecurrentParishFields.style.display = 'none'; 
}
});


///// groom section 

// Fetch units on page load
fetch('/api/units/')
.then(response => response.json())
.then(data => {
  const groomunitsSelect = document.getElementById('groom-units'); // Ensure the ID matches your HTML
  groomunitsSelect.innerHTML = '<option value="">Select Units</option>'; // Default option

  data.forEach(unit => {
    const option = document.createElement('option');

    option.setAttribute('data-unit-id', unit.id);
    option.value = unit.unit_name;
    option.text = unit.unit_name;
    groomunitsSelect.appendChild(option);
  });
})
.catch(error => console.error('Error fetching units:', error));

// Add event listener for unit selection
document.getElementById('groom-units').addEventListener('change', function () {
const selectedUnitId = this.options[this.selectedIndex].getAttribute('data-unit-id');
const groomhousesSelect = document.getElementById('groom-house'); // Ensure the ID matches your HTML

if (selectedUnitId) {
  fetch('/api/houses/')
    .then(response => response.json())
    .then(data => {
      const filteredHouses = data.filter(house => house.unit.id === parseInt(selectedUnitId));
      groomhousesSelect.innerHTML = '<option value="">Select House</option>'; // Reset house dropdown

      filteredHouses.forEach(house => {
        const option = document.createElement('option');
        option.setAttribute('data-house-id', house.id);
        option.value = house.house_name;
        option.text = `${house.house_name} - ${house.father_name}`;
        groomhousesSelect.appendChild(option);
      });
    })
    .catch(error => console.error('Error fetching houses:', error));
} else {
  groomhousesSelect.innerHTML = '<option value="">------</option>'; // Reset if no unit selected
}
});

// Add event listener for house selection
document.getElementById('groom-house').addEventListener('change', function () {
const selectedGroomHouseId = this.options[this.selectedIndex].getAttribute('data-house-id');
const groommotherInput = document.getElementById('groom-mother'); // Ensure the ID matches your HTML
const groomfatherInput = document.getElementById('groom-father-name'); // Ensure the ID matches your HTML
const groomnameSelect = document.getElementById('groom-name'); // Ensure the ID matches your HTML

if (selectedGroomHouseId) {
  // Fetch house details
  fetch(`/api/houses/${selectedGroomHouseId}/`)
    .then(response => response.json())
    .then(houseData => {

      // Populate father and mother names
      groomfatherInput.value = houseData.father_name || 'No Father Name Found'; // Handle null case
      groommotherInput.value = houseData.mother_name || 'No Mother Name Found'; // Handle null case
    })
    .catch(error => console.error('Error fetching house details:', error));

  // Fetch members for the selected house
  fetch('/api/members/')
    .then(response => response.json())
    .then(memberData => {
        const filteredMembers = memberData.filter(
            member => member.house.id === parseInt(selectedGroomHouseId) && member.type === 'Son'
          );
  

      groomnameSelect.innerHTML = '<option value="">Select Groom</option>'; // Reset member dropdown
      if (filteredMembers.length > 0) {
        filteredMembers.forEach(member => {
          const option = document.createElement('option');
          option.setAttribute('data-groom-id', member.id);
          option.value = member.name;
          option.text = `${member.name} - ${member.type}`;
          groomnameSelect.appendChild(option);
        });
      } else {
        groomnameSelect.innerHTML = '<option value="">No Groom found</option>';
      }
    })
    .catch(error => console.error('Error fetching members:', error));
} else {
  // Clear mother and father name input if no house selected
  groommotherInput.value = ''; 
  groomfatherInput.value = ''; 
  groomnameSelect.innerHTML = '<option value="">------</option>'; // Reset member dropdown
}
});

// Add event listener for member selection
document.getElementById('groom-name').addEventListener('change', function () {
const selectedGroomNameId = this.options[this.selectedIndex].getAttribute('data-groom-id');
const groomdobInput = document.getElementById('groom_date_of_birth'); // Ensure the ID matches your HTML
const groombaptismDateInput = document.getElementById('groom-baptism-date'); // Ensure the ID matches your HTML

if (selectedGroomNameId) {
  fetch(`/api/members/${selectedGroomNameId}/`)
    .then(response => response.json())
    .then(memberData => {

      groomdobInput.value = memberData.date_of_birth || 'N/A'; // Handle missing values
      groombaptismDateInput.value = memberData.date_of_baptism || 'N/A'; // Handle missing values
    })
    .catch(error => console.error('Error fetching member details:', error));
} else {
  groomdobInput.value = ''; // Clear DOB input
  groombaptismDateInput.value = ''; // Clear baptism date input
}
});


//// groom section endsss




//// bride section starts


// Fetch units on page load
fetch('/api/units/')
.then(response => response.json())
.then(data => {
  const brideunitsSelect = document.getElementById('bride-units'); // Ensure the ID matches your HTML
  brideunitsSelect.innerHTML = '<option value="">Select Units</option>'; // Default option

  data.forEach(unit => {
    const option = document.createElement('option');
    option.setAttribute('data-unit-id', unit.id);
    option.value = unit.unit_name;
    option.text = unit.unit_name;
    brideunitsSelect.appendChild(option);
  });
})
.catch(error => console.error('Error fetching units:', error));

// Add event listener for unit selection
document.getElementById('bride-units').addEventListener('change', function () {
const selectedUnitId = this.options[this.selectedIndex].getAttribute('data-unit-id');
const bridehousesSelect = document.getElementById('bride-house'); // Ensure the ID matches your HTML

if (selectedUnitId) {
  fetch('/api/houses/')
    .then(response => response.json())
    .then(data => {
      const filteredHouses = data.filter(house => house.unit.id === parseInt(selectedUnitId));
      bridehousesSelect.innerHTML = '<option value="">Select House</option>'; // Reset house dropdown

      filteredHouses.forEach(house => {
        const option = document.createElement('option');
        option.setAttribute('data-house-id', house.id);
        option.value = house.house_name;
        option.text = `${house.house_name} - ${house.father_name}`;
        bridehousesSelect.appendChild(option);
      });
    })
    .catch(error => console.error('Error fetching houses:', error));
} else {
  bridehousesSelect.innerHTML = '<option value="">------</option>'; // Reset if no unit selected
}
});

// Add event listener for house selection
document.getElementById('bride-house').addEventListener('change', function () {
const selectedbrideHouseId = this.options[this.selectedIndex].getAttribute('data-house-id');
const bridemotherInput = document.getElementById('bride-mother'); // Ensure the ID matches your HTML
const bridefatherInput = document.getElementById('bride-father-name'); // Ensure the ID matches your HTML
const bridenameSelect = document.getElementById('bride-name'); // Ensure the ID matches your HTML

if (selectedbrideHouseId) {
  // Fetch house details
  fetch(`/api/houses/${selectedbrideHouseId}/`)
    .then(response => response.json())
    .then(houseData => {

      // Populate father and mother names
      bridefatherInput.value = houseData.father_name || 'No Father Name Found'; // Handle null case
      bridemotherInput.value = houseData.mother_name || 'No Mother Name Found'; // Handle null case
    })
    .catch(error => console.error('Error fetching house details:', error));

  // Fetch members for the selected house
  fetch('/api/members/')
    .then(response => response.json())
    .then(memberData => {
        const filteredMembers = memberData.filter(
            member => member.house.id === parseInt(selectedbrideHouseId) && member.type === 'Daughter'
          );

      bridenameSelect.innerHTML = '<option value="">Select Bride</option>'; // Reset member dropdown
      if (filteredMembers.length > 0) {
        filteredMembers.forEach(member => {
          const option = document.createElement('option');
          option.setAttribute('data-bride-id', member.id);
          option.value = member.name;
          option.text = `${member.name} - ${member.type}`;
          bridenameSelect.appendChild(option);
        });
      } else {
        bridenameSelect.innerHTML = '<option value="">No Bride found</option>';
      }
    })
    .catch(error => console.error('Error fetching members:', error));
} else {
  // Clear mother and father name input if no house selected
  bridemotherInput.value = ''; 
  bridefatherInput.value = ''; 
  bridenameSelect.innerHTML = '<option value="">------</option>'; // Reset member dropdown
}
});

// Add event listener for member selection
document.getElementById('bride-name').addEventListener('change', function () {
const selectedbrideNameId = this.options[this.selectedIndex].getAttribute('data-bride-id');
const bridedobInput = document.getElementById('bride_date_of_birth'); // Ensure the ID matches your HTML
const bridebaptismDateInput = document.getElementById('bride-baptism-date'); // Ensure the ID matches your HTML

if (selectedbrideNameId) {
  fetch(`/api/members/${selectedbrideNameId}/`)
    .then(response => response.json())
    .then(memberData => {

      bridedobInput.value = memberData.date_of_birth || 'N/A'; // Handle missing values
      bridebaptismDateInput.value = memberData.date_of_baptism || 'N/A'; // Handle missing values
    })
    .catch(error => console.error('Error fetching member details:', error));
} else {
  bridedobInput.value = ''; // Clear DOB input
  bridebaptismDateInput.value = ''; // Clear baptism date input
}
});


//// bride section ends 


