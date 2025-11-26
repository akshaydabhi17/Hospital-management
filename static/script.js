// // Doctor list by department
// const doctors = {
//   general: ["Dr. Mehta", "Dr. Sharma"],
//   cardiology: ["Dr. Patel", "Dr. Verma"],
//   neurology: ["Dr. Nair", "Dr. Kapoor"],
//   orthopedics: ["Dr. Singh", "Dr. Gupta"],
//   pediatrics: ["Dr. Iyer", "Dr. Khan"],
//   dermatology: ["Dr. Bose", "Dr. Das"]
// };

// const departmentSelect = document.getElementById("department");
// const doctorSelect = document.getElementById("doctor");

// // Update doctors based on department
// departmentSelect.addEventListener("change", function () {
//   const dept = this.value;
//   doctorSelect.innerHTML = '<option value="" disabled selected>Select doctor</option>';

//   if (doctors[dept]) {
//     doctors[dept].forEach(doc => {
//       const option = document.createElement("option");
//       option.value = doc;
//       option.textContent = doc;
//       doctorSelect.appendChild(option);
//     });
//   }
// });

// // Form submit
// const form = document.getElementById("appointmentForm");
// const successMsg = document.getElementById("successMsg");

// form.addEventListener("submit", function (e) {
//   e.preventDefault();

//   if (form.checkValidity()) {
//     successMsg.style.display = "block";
//     form.reset();
//     doctorSelect.innerHTML = '<option value="" disabled selected>Select doctor</option>';

//     setTimeout(() => {
//       successMsg.style.display = "none";
//     }, 3000);
//   } else {
//     alert("Please fill all required fields correctly.");
//   }
// });
