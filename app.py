import streamlit as st
from database_service import DatabaseService
from security_service import sanitize_input, mask_pii
from nlp_service import analyze_sentiment
from ai_ops_service import auto_categorize, smart_assign, estimate_effort
from analytics_service import generate_dashboard_data
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="IT Support Ecosystem", layout="wide")

# Initialize session state
if 'role' not in st.session_state:
    st.session_state.role = None
if 'db_service' not in st.session_state:
    st.session_state.db_service = DatabaseService()

# Sidebar Login
with st.sidebar:
    st.title("🔐 IT Support Ecosystem")
    role = st.selectbox("Login as:", ["", "User", "Engineer", "Admin"])
    
    if st.button("Login") and role:
        st.session_state.role = role
        st.rerun()
    
    if st.session_state.role:
        if st.button("Logout"):
            st.session_state.role = None
            st.rerun()

# Role-based views
if not st.session_state.role:
    st.title("🚀 Welcome to Intelligent IT Support Ecosystem")
    st.info("Please select your role from the sidebar to continue.")
else:
    db = st.session_state.db_service
    
    if st.session_state.role == "User":
        ### USER PORTAL
        st.header("📝 User Portal - Create Support Ticket")
        
        with st.form("ticket_form"):
            user_name = st.text_input("Your Name")
            issue = st.text_area("Describe your issue", height=100)
            # priority = st.selectbox("Priority", ["Low", "Medium", "High", "Critical"])
            priority = ""
            
            submit = st.form_submit_button("Submit Ticket")
            
            if submit and user_name and issue:
                # Security & AI Processing
                clean_issue = sanitize_input(issue)
                masked_issue = mask_pii(clean_issue)
                sentiment = analyze_sentiment(clean_issue)
                category = auto_categorize(clean_issue)
                engineer = smart_assign(category)
                priority= sentiment.get('label', 'low')  # Set priority based on sentiment analysis
                effort = estimate_effort(priority)
                
                # Sanitize and create ticket
                ticket_id = db.create_ticket(
                    sanitize_input(user_name), 
                    masked_issue, 
                    priority, 
                    category, 
                    sentiment,
                    effort,
                    engineer
                )
                
                # Auto-assign
                # db.update_ticket_status(ticket_id, "Assigned", engineer)
                
                st.success(f"✅ Ticket #{ticket_id[:8]} created and assigned to {engineer}")
                st.json({
                    "Category": category,
                    "Sentiment": sentiment,
                    "Effort Estimate": effort,
                    "Assigned To": engineer
                })
    
    # elif st.session_state.role == "Engineer":
    #     ### ENGINEER CONSOLE
    #     st.header("Engineer Console")
    #     engineer_name = st.selectbox("Select Engineer", 
    #                                ["Alice (Network)", "Bob (Hardware)", "Charlie (Software)"])
        
    #     tickets = db.fetch_tickets_by_engineer(engineer_name)
        
    #     if tickets:
    #         df_tickets = pd.DataFrame(tickets)
    #         st.subheader(f"Assigned Tickets ({len(tickets)})")
    #         st.dataframe(df_tickets[['issue', 'priority', 'status', 'created_at', "time_remaining" ]].style)
            
        #     # Bulk actions
        #     st.subheader("Bulk Actions")
        #     for idx, ticket in enumerate(tickets):
        #         ticket_id_str = str(ticket["_id"])  # convert ObjectId to string
        #         with st.expander(f"Ticket {ticket_id_str[:8]} - {ticket['issue'][:50]}..."):
        #             col1, col2 = st.columns(2)
        #             with col1:
        #                 status_options = ["Open", "In Progress", "Resolved", "Closed"]
        #                 current_status = ticket.get("status", "Open")

        #                 try:
        #                     default_index = status_options.index(current_status)
        #                 except ValueError:
        #                     default_index = 0
        #                 new_status = st.selectbox(
        #                         f"Status {idx}",
        #                         status_options,
        #                         index=default_index,
        #                   )
        #             with col2:
        #                 if st.button(f"Update Status {idx}", key=f"update_{idx}"):
        #                     if db.update_ticket_status(str(ticket['_id']), new_status, engineer_name):
        #                         st.success("✅ Status updated!")
        #                         st.rerun()
        # else:
        #     st.info("No tickets assigned yet.")
    

    elif st.session_state.role == "Engineer":
        ### ENGINEER CONSOLE
        st.header("Engineer Console")
        engineer_name = st.selectbox(
            "Select Engineer",
            ["Alice (Network)", "Bob (Hardware)", "Charlie (Software)"]
        )

        tickets = db.fetch_tickets_by_engineer(engineer_name)

        if tickets:
            df_tickets = pd.DataFrame(tickets)

            # ---------- NEW BLOCK START ----------
            # Ensure created_at is datetime
            df_tickets["created_at"] = pd.to_datetime(df_tickets["created_at"])

            # Parse effort_estimate like "4 Hours", "24 Hours"
            def effort_to_hours(x):
                if not isinstance(x, str):
                    return 4
                try:
                    return int(x.split()[0])  # "4 Hours" -> 4
                except Exception:
                    return 0

            df_tickets["effort_hours"] = df_tickets["effort_estimate"].apply(effort_to_hours)

            # Compute due time = created_at + effort
            df_tickets["due_time"] = df_tickets["created_at"] + pd.to_timedelta(
                df_tickets["effort_hours"], unit="h"
            )

            # Current time (UTC to match created_at)
            now = pd.Timestamp.utcnow()

            # Time remaining as timedelta
        
            df_tickets["due_time"] = pd.to_datetime(df_tickets["due_time"]).dt.tz_localize("UTC")
            now = pd.Timestamp.now(tz="UTC")
            df_tickets["time_remaining"] = df_tickets["due_time"] - now
            # Optional: nicer string format, e.g. "3h 20m"
            df_tickets["time_remaining"] = df_tickets["time_remaining"].apply(
                lambda td: f"{int(td.total_seconds()//3600)}h {int((td.total_seconds()%3600)//60)}m"
                if pd.notnull(td) else ""
            )
            # ---------- NEW BLOCK END ----------

            st.subheader(f"Assigned Tickets ({len(tickets)})")
            st.dataframe(
                df_tickets[["issue", "priority", "status", "created_at", "time_remaining"]].style
            )

                     # Bulk actions
            st.subheader("Bulk Actions")
            for idx, ticket in enumerate(tickets):
                ticket_id_str = str(ticket["_id"])  # convert ObjectId to string
                with st.expander(f"Ticket {ticket_id_str[:8]} - {ticket['issue'][:50]}..."):
                    col1, col2 = st.columns(2)
                    with col1:
                        status_options = ["Open", "In Progress", "Resolved", "Closed"]
                        current_status = ticket.get("status", "Open")

                        try:
                            default_index = status_options.index(current_status)
                        except ValueError:
                            default_index = 0
                        new_status = st.selectbox(
                                f"Status {idx}",
                                status_options,
                                index=default_index,
                          )
                    with col2:
                        if st.button(f"Update Status {idx}", key=f"update_{idx}"):
                            if db.update_ticket_status(str(ticket['_id']), new_status, engineer_name):
                                st.success("✅ Status updated!")
                                st.rerun()
        else:
            st.info("No tickets assigned yet.")
    

    elif st.session_state.role == "Admin":
        ### ADMIN DASHBOARD
        st.header("📊 Admin Dashboard")
        
        df = generate_dashboard_data()
        if not df.empty:
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Tickets", len(df))
            with col2:
                st.metric("Open Tickets", len(df[df['status'] == 'Open']))
            with col3:
                avg_sentiment = df['sentiment'].apply(lambda x: x['polarity'] if isinstance(x, dict) else 0).mean()
                st.metric("Avg Sentiment", f"{avg_sentiment:.2f}")
            with col4:
                st.metric("High Priority", len(df[df['priority'] == 'High']))
            
            # Visualizations
            tab1, tab2, tab3 = st.tabs(["Status", "Priority", "Category"])
            
            with tab1:
                fig_status = px.pie(df, names='status', title='Tickets by Status')
                st.plotly_chart(fig_status, use_container_width=True)
            
            with tab2:
                fig_priority = px.bar(df, x='priority', title='Tickets by Priority')
                st.plotly_chart(fig_priority, use_container_width=True)
            
            with tab3:
                st.dataframe(df[['user', 'assigned_to', 'category', 'priority', 'status', 'created_at']])
        else:
            st.info("No data available. Create some tickets first!")
