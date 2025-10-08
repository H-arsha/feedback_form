$(document).ready(function(){
  $("#feedbackForm").on("submit", function(){
    const email = $("input[name='email']").val();
    if (!email.includes("@")) {
      alert("Please enter a valid email!");
      return false;
    }
  });
});
