import { useSelector } from "react-redux";

function RiskAssessment() {
  const complaint = useSelector((state) => state.complaint.complaint);

  if (!complaint) {
    return (
      <div className="risk-assessment empty">
        <p className="section-title">AI Co-Pilot Risk Assessment</p>
        <p className="empty-state">
          Risk assessment will appear here once a complaint is logged.
        </p>
      </div>
    );
  }

  return (
    <div className="risk-assessment">
      <p className="section-title">AI Co-Pilot Risk Assessment</p>

      <div className="risk-row">
        <span className={`severity-badge severity-${(complaint.risk_severity || "").toLowerCase()}`}>
          {complaint.risk_severity || "Pending"}
        </span>
        {complaint.is_duplicate === "Yes" && (
          <span className="duplicate-badge">
            Possible duplicate of #{complaint.duplicate_of_id}
          </span>
        )}
      </div>
      <div className="completeness-block">
        <div className="completeness-header">
          <label>Complaint Completeness</label>
          <span className="completeness-percent">{complaint.completeness_score ?? 0}%</span>
        </div>
        <div className="completeness-bar-track">
          <div
            className="completeness-bar-fill"
            style={{ width: `${complaint.completeness_score ?? 0}%` }}
          />
        </div>
        {complaint.missing_fields?.length > 0 && (
          <div className="missing-chips">
            {complaint.missing_fields.map((field) => (
              <span className="missing-chip" key={field}>
                {field}
              </span>
            ))}
          </div>
        )}
      </div>

      <div className="risk-field">
        <label>Recommended Next Action</label>
        <p>{complaint.recommended_action || "—"}</p>
      </div>

      <div className="risk-field">
        <label>Root Cause Suggestion</label>
        <p>{complaint.root_cause_suggestion || "—"}</p>
      </div>

      <div className="risk-field">
        <label>CAPA Recommendation</label>
        <p>{complaint.capa_recommendation || "—"}</p>
      </div>

      <div className="risk-field">
        <label>AI Summary</label>
        <p>{complaint.ai_summary || "—"}</p>
      </div>
    </div>
  );
}

export default RiskAssessment;