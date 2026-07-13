import { useState } from "react";
import Form from "./Form";

export default function App() {

  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: "",
    role: "guest",
  });

  const [login, setLogin] = useState({
    username: "",
    password: "",
  });

  async function register(data) {
    const res = await fetch("http://127.0.0.1:8000/v1/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });
    const result = await res.json();
    if (res.ok) {
      alert("Register Success");

      setFormData({
        name: "",
        email: "",
        password: "",
        role: "guest",
      });
    } else {
      alert(result.detail || "Register Failed");
    }
  }
  function handleLoginChange(e) {
    setLogin({
      ...login,
      [e.target.name]: e.target.value,
    });
  }
  async function loginUser(e) {
    e.preventDefault();
    const form = new URLSearchParams();
    form.append("username", login.username);
    form.append("password", login.password);

    const res = await fetch("http://127.0.0.1:8000/v1/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body: form,
    });
    const data = await res.json();
    if (res.ok) {

      console.log("Bearer Token:");
      console.log(data.access_token);

      localStorage.setItem("token", data.access_token);

      const profile = await fetch(
          "http://127.0.0.1:8000/v1/profile",
          {
            method: "GET",
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        );

        const profileData = await profile.json();
        console.log("Profile:", profileData);

      alert("Login Success");
    } else {
      alert(data.detail);
    }
  }
  return (
    <div style={{ padding: 20 }}>

      <Form
        formData={formData}
        setFormData={setFormData}
        submit={register}
      />
      <hr />
      <h2>Login</h2>
      <form onSubmit={loginUser}>
        <input
          type="text"
          name="username"
          placeholder="Username"
          value={login.username}
          onChange={handleLoginChange}
        />
        <br /><br />
        <input
          type="password"
          name="password"
          placeholder="Password"
          value={login.password}
          onChange={handleLoginChange}
        />
        <br /><br />
        <button type="submit">
          Login
        </button>
      </form>
    </div>
  );
}




// import { useState } from "react";

// export default function Login() {
//   const [username, setUsername] = useState("");
//   const [password, setPassword] = useState("");

//   const handleLogin = async (e) => {
//     e.preventDefault();

//     const formData = new URLSearchParams();
//     formData.append("username", username);
//     formData.append("password", password);

//     try {
//       const response = await fetch("http://127.0.0.1:8000/m1/user/login", {
//         method: "POST",
//         headers: {
//           "Content-Type": "application/x-www-form-urlencoded",
//         },
//         body: formData,
//       });

//       const data = await response.json();

//       console.log("Status:", response.status);
//       console.log("Response:", data);

//       if (response.ok) {
//         localStorage.setItem("token", data.access_token);
//         console.log("Token:", data.access_token);
//         alert("Login Successful");
//       } else {
//         alert(data.detail);
//       }
//     } catch (error) {
//       console.error(error);
//       alert("Server Error");
//     }
//   };

//   return (
//     <div>
//       <form onSubmit={handleLogin}>
//         <input type="text" placeholder="Username" value={username} onChange={(e) => setUsername(e.target.value)} /><br /><br />
//         <input type="password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} /><br /><br />
//         <button type="submit">Login</button>
//       </form>
//     </div>
//   );
// } 