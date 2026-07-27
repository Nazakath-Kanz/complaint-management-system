import ComplaintForm from "./components/ComplaintForm";
import RiskAssessment from "./components/RiskAssessment";
import CopilotChat from "./components/CopilotChat";

function App() {
  return (
    <div className="app-layout">
      <div className="left-panel">
        <ComplaintForm />
      </div>
      <div className="right-panel">
        <CopilotChat />
        <RiskAssessment />
      </div>
    </div>
  );
}

export default App;