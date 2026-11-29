import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(14, 9), dpi=300)
ax.set_xlim(0, 14)
ax.set_ylim(0, 9)
ax.axis('off')
fig.patch.set_facecolor('#F8FAFC')

ax.text(7, 8.6, 'Data Flow Diagram (DFD) — Smart Health Monitoring System "PulseGuard Pro"',
        fontsize=15, fontweight='bold', ha='center', va='center', color='#0F172A')
ax.text(7, 8.25, 'Privacy Impact Assessment (GDPR Art. 35) | Variant 1',
        fontsize=10.5, ha='center', va='center', color='#475569')

boundaries = [
    (0.3, 4.7, 3.8, 3.1, 'Trust Boundary 1: User Environment (Edge)', '#EFF6FF', '#3B82F6'),
    (4.7, 3.8, 4.6, 4.0, 'Trust Boundary 2: Cloud Infrastructure (EU)', '#F0FDF4', '#16A34A'),
    (9.9, 3.8, 3.8, 4.0, 'Trust Boundary 3: External & User Access', '#FEFCE8', '#CA8A04'),
    (0.3, 0.4, 13.4, 2.8, 'Trust Boundary 4: Privacy & Security Controls (Privacy by Design)', '#F8FAFC', '#64748B')
]

for x, y, w, h, label, fc, ec in boundaries:
    rect = mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.2",
                                   facecolor=fc, edgecolor=ec, linestyle='--', linewidth=1.5, alpha=0.7)
    ax.add_patch(rect)
    ax.text(x + 0.15, y + h - 0.2, label, fontsize=8.5, fontweight='bold', color=ec, va='top')

def draw_node(ax, x, y, w, h, title, subtitle, bg_color, border_color):
    box = mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.15",
                                  facecolor=bg_color, edgecolor=border_color, linewidth=1.8)
    ax.add_patch(box)
    ax.text(x + w/2, y + h*0.65, title, fontsize=9.5, fontweight='bold', ha='center', va='center', color='#0F172A')
    ax.text(x + w/2, y + h*0.30, subtitle, fontsize=7.8, ha='center', va='center', color='#334155')

draw_node(ax, 0.6, 6.4, 3.2, 0.9, '1.0 Wearable Sensor (PulseGuard)', 'PPG (HR/SpO2), Accel, Sleep, GPS', '#DBEAFE', '#2563EB')
draw_node(ax, 0.6, 5.0, 3.2, 0.9, '2.0 Mobile Companion App', 'Local SQLCipher DB, Consent UI, Sync', '#DBEAFE', '#2563EB')
draw_node(ax, 5.0, 6.4, 4.0, 0.9, '3.0 API Gateway & Auth Service', 'TLS 1.3, OAuth 2.0 / OIDC, Tokenization', '#DCFCE7', '#15833D')
draw_node(ax, 5.0, 5.15, 4.0, 0.85, '4.0 Health Data Lake (Pseudonymized)', 'AES-256-GCM, EU-Central (Frankfurt)', '#DCFCE7', '#15833D')
draw_node(ax, 5.0, 4.0, 4.0, 0.85, '5.0 AI Analytics & Anomaly Engine', 'Arrhythmia & Sleep Pattern ML Models', '#DCFCE7', '#15833D')
draw_node(ax, 10.2, 6.4, 3.2, 0.9, '6.0 User Dashboard & Export', 'GDPR Art. 15/20 JSON/CSV Export, Erase', '#FEF9C3', '#A16207')
draw_node(ax, 10.2, 5.15, 3.2, 0.85, '7.0 Healthcare Provider Portal', 'Explicit Opt-In Sharing (FHIR API)', '#FEF9C3', '#A16207')
draw_node(ax, 10.2, 4.0, 3.2, 0.85, '8.0 Research Sandbox (Opt-in)', 'k-Anonymity & Differential Privacy', '#FEF9C3', '#A16207')
draw_node(ax, 0.6, 1.7, 3.9, 1.0, 'C1. Consent & DSR Manager', 'Granular Opt-In (GPS/Health), Right to Erasure', '#E2E8F0', '#475569')
draw_node(ax, 5.05, 1.7, 3.9, 1.0, 'C2. KMS & Identity Vault', 'Hardware HSM, Separation of PII & Health Data', '#E2E8F0', '#475569')
draw_node(ax, 9.5, 1.7, 3.9, 1.0, 'C3. Audit Log & Retention Engine', 'Immutable SIEM Logs, Auto-TTL Deletion (24m)', '#E2E8F0', '#475569')
draw_node(ax, 0.6, 0.55, 12.8, 0.85, 'GDPR Art. 9 (Special Category Data) & Art. 25 (Privacy by Design) Safeguards',
          'Data Minimization • On-Device Edge Pre-processing • Zero-Knowledge Encryption Option • DPO Oversight', '#F1F5F9', '#64748B')

arrow_kw = dict(arrowstyle='-|>,head_length=0.6,head_width=0.35', lw=1.6, color='#1E293B')
dash_arrow_kw = dict(arrowstyle='-|>,head_length=0.5,head_width=0.3', lw=1.3, color='#64748B', linestyle=':')

ax.annotate('', xy=(2.2, 5.95), xytext=(2.2, 6.38), arrowprops=arrow_kw)
ax.text(2.3, 6.16, 'BLE 5.3 (AES-CCM)', fontsize=7.2, color='#1E293B', fontweight='bold')
ax.annotate('', xy=(4.98, 6.85), xytext=(3.82, 5.55),
            arrowprops=dict(arrowstyle='-|>,head_length=0.6,head_width=0.35', lw=1.6, color='#1E293B', connectionstyle="arc3,rad=-0.15"))
ax.text(3.85, 6.55, 'HTTPS / TLS 1.3\n(Encrypted Payload)', fontsize=7.2, color='#1E293B', fontweight='bold')
ax.annotate('', xy=(7.0, 6.02), xytext=(7.0, 6.38), arrowprops=arrow_kw)
ax.text(7.1, 6.2, 'Pseudonymized ID', fontsize=7.2, color='#1E293B')
ax.annotate('', xy=(7.0, 4.87), xytext=(7.0, 5.13), arrowprops=arrow_kw)
ax.text(7.1, 4.98, 'Feature Vectors', fontsize=7.2, color='#1E293B')
ax.annotate('', xy=(10.18, 6.85), xytext=(9.02, 5.75),
            arrowprops=dict(arrowstyle='-|>,head_length=0.6,head_width=0.35', lw=1.6, color='#1E293B', connectionstyle="arc3,rad=-0.12"))
ax.text(9.05, 6.55, 'User Token\n(TLS 1.3)', fontsize=7.2, color='#1E293B')
ax.annotate('', xy=(10.18, 5.58), xytext=(9.02, 5.58), arrowprops=arrow_kw)
ax.text(9.1, 5.7, 'Explicit Consent\n(E2EE)', fontsize=7.2, color='#1E293B')
ax.annotate('', xy=(10.18, 4.42), xytext=(9.02, 4.42), arrowprops=arrow_kw)
ax.text(9.1, 4.55, 'Anonymized\nAggregates', fontsize=7.2, color='#1E293B')

ax.annotate('', xy=(2.2, 4.98), xytext=(2.2, 2.72), arrowprops=dash_arrow_kw)
ax.annotate('', xy=(7.0, 3.98), xytext=(7.0, 2.72), arrowprops=dash_arrow_kw)
ax.annotate('', xy=(11.8, 3.98), xytext=(11.8, 2.72), arrowprops=dash_arrow_kw)

plt.tight_layout()
plt.savefig('data-flow-diagram.png', dpi=300, bbox_inches='tight')
print("Діаграму data-flow-diagram.png успішно створено!")
