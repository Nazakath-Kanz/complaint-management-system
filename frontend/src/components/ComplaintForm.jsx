import { useDispatch, useSelector } from "react-redux";
import { resetComplaint } from "../store/complaintSlice";

const FIELD_SECTIONS = [
  {
    title: "1. Origin & Customer Details",
    fields: [
      { key: "complaint_source", label: "Complaint Source" },
      { key: "customer_name", label: "Customer Name" },
    ],
  },
  {
    title: "2. Product & Batch Identification",
    fields: [
      { key: "product_name", label: "Product Name" },
      { key: "product_strength", label: "Product Strength / Grade" },
      { key: "batch_number", label: "Batch / Lot Number" },
      { key: "manufacturing_date", label: "Manufacturing Date" },
      { key: "expiry_date", label: "Expiry Date" },
      { key: "quantity_affected", label: "Quantity Affected" },
    ],
  },
  {
    title: "3. Complaint Details",
    fields: [
      { key: "complaint_type", label: "Complaint Type" },
      { key: "complaint_date", label: "Complaint Date" },
      { key: "complaint_description", label: "Detailed Complaint Description", isTextarea: true },
    ],
  },
  {
    title: "4. Initial Assessment & Priority",
    fields: [
      { key: "initial_severity", label: "Initial Severity" },
      { key: "priority", label: "Priority" },
    ],
  },
];

function ComplaintForm() {
  const complaint = useSelector((state) => state.complaint.complaint);
  const dispatch = useDispatch();

  const getValue = (key) => complaint?.[key] ?? "";

  return (
    <div className="complaint-form">
      <div className="form-header">
        <div>
          <h1>Log Customer Complaint</h1>
          <p className="form-subtitle">API &amp; FDF Quality Assurance Module</p>
        </div>
        <span className="status-badge">{complaint?.status ?? "Pending Triage"}</span>
      </div>

      {FIELD_SECTIONS.map((section) => (
        <div className="form-section" key={section.title}>
          <p className="section-title">{section.title}</p>
          <div className="field-grid">
            {section.fields.map((field) => (
              <div
                className={field.isTextarea ? "field full-width" : "field"}
                key={field.key}
              >
                <label>{field.label}</label>
                {field.isTextarea ? (
                  <textarea
                    value={getValue(field.key)}
                    placeholder="AI will synthesize the complaint into a formal QMS description..."
                    disabled
                  />
                ) : (
                  <input
                    type="text"
                    value={getValue(field.key)}
                    placeholder="Awaiting AI extraction..."
                    disabled
                  />
                )}
              </div>
            ))}
          </div>
        </div>
      ))}

      <div className="form-actions">
        <button className="btn-secondary" onClick={() => dispatch(resetComplaint())}>
          Reset Form
        </button>
        <button className="btn-primary" disabled={!complaint}>
          Save Complaint
        </button>
      </div>
    </div>
  );
}

export default ComplaintForm;