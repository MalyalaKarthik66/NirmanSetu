import React from 'react';
import { Building2, Clock, Mail, MapPin, Phone, ShieldAlert } from 'lucide-react';

export const ContactsGovView: React.FC = () => {
  const offices = [
    {
      office: 'MA&UD State Secretariat Nodal Cell',
      authority: 'Special Chief Secretary, MA&UD Department',
      address: 'Dr. B.R. Ambedkar Telangana State Secretariat, Tank Bund, Hyderabad – 500022',
      phone: '040-23450076 / 1800-599-2266',
      email: 'secy-maud@telangana.gov.in',
      hours: '10:30 AM – 5:00 PM (Working Days)',
    },
    {
      office: 'GHMC Chief City Planner (Town Planning Wing)',
      authority: 'Greater Hyderabad Municipal Corporation',
      address: 'CC Complex, 5th Floor, Tank Bund Road, Lower Tank Bund, Hyderabad – 500063',
      phone: '040-21111111 / 155304',
      email: 'ccp@ghmc.gov.in',
      hours: '10:30 AM – 5:00 PM (Citizen Grievance: Mondays)',
    },
    {
      office: 'Cyberabad & Malkajgiri Municipal Corporations (CURE Desk)',
      authority: 'Western IT Corridor & Northern Zone Town Planning',
      address: 'Serilingampally / Kukatpally & Malkajgiri Zonal Commissionerates, Hyderabad',
      phone: '1800-599-2266',
      email: 'support-buildnow@telangana.gov.in',
      hours: '10:30 AM – 5:00 PM',
    },
    {
      office: 'HMDA Metropolitan Planning & Master Plan Cell',
      authority: 'Hyderabad Metropolitan Development Authority',
      address: 'Swarnajayanthi Complex, Sanjeeva Reddy Nagar, Ameerpet, Hyderabad – 500038',
      phone: '040-27003313 / 1800-599-8888',
      email: 'mc@hmda.gov.in',
      hours: '10:30 AM – 5:00 PM',
    },
    {
      office: 'HYDRAA Lake FTL & Asset Protection Control Room',
      authority: 'Commissioner, HYDRAA',
      address: 'Buddha Bhavan Complex, MG Road, Ranigunj, Secunderabad – 500003',
      phone: '040-29560509 / 9000113667',
      email: 'commissioner-hydraa@telangana.gov.in',
      hours: '24×7 Asset & Flood Monitoring',
    },
    {
      office: 'Telangana Fire (MSB NOC Cell) & TG-RERA Helpdesk',
      authority: 'Director General Fire Services / Chairman TG-RERA',
      address: 'BRKR Bhavan, Tank Bund (TGFD) / AC Guards, Masab Tank (TG-RERA), Hyderabad',
      phone: '040-23442944 / 040-29394972',
      email: 'firenoc-tg@telangana.gov.in',
      hours: '10:30 AM – 5:00 PM',
    },
  ];

  return (
    <div className="space-y-7">
      <div className="gov-card p-6 border-l-4 border-l-civic-800">
        <p className="text-xs font-bold uppercase tracking-wider text-amber-700">
          Government of Telangana • Citizen Helpdesk &amp; Directory
        </p>
        <h1 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900 mt-1">
          Official Contacts, Zonal Town Planning Offices &amp; Helplines
        </h1>
        <p className="text-xs sm:text-sm text-muted mt-1">
          Reach out to state secretariat nodal desks, municipal town planning wings, or toll-free citizen helplines for building permission, land record, or NOC assistance.
        </p>
      </div>

      {/* Emergency & Toll-Free Quick Strip */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: 'BuildNow / TG-bPASS Toll-Free', num: '1800-599-2266', sub: 'Building & Layout Permissions' },
          { label: 'Bhu Bharati & IGRS Helpline', num: '1800-599-4788', sub: 'Land Records, EC & Registration' },
          { label: 'GHMC / HYDRAA Citizen Helpline', num: '040-21111111', sub: 'Urban Civic & FTL Queries' },
          { label: 'Vigilance & Anti-Corruption (ACB)', num: '1064', sub: 'Toll-Free Integrity Helpline' },
        ].map((item) => (
          <div key={item.label} className="bg-civic-900 text-white rounded-xl p-4 border-b-4 border-amber-500">
            <p className="text-[11px] font-semibold text-amber-300 uppercase tracking-wide">{item.label}</p>
            <p className="font-mono text-xl font-bold text-white mt-1">{item.num}</p>
            <p className="text-[11px] text-[#C8E0D1] mt-0.5">{item.sub}</p>
          </div>
        ))}
      </div>

      {/* Detailed Departmental Offices Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {offices.map((o) => (
          <div key={o.office} className="gov-card p-5 space-y-2.5">
            <div className="flex items-start justify-between gap-2 border-b border-borderwarm pb-2">
              <div>
                <h2 className="font-serif text-lg font-bold text-civic-900">{o.office}</h2>
                <p className="text-xs font-semibold text-amber-800">{o.authority}</p>
              </div>
              <Building2 className="w-5 h-5 text-civic-700 shrink-0" />
            </div>

            <div className="space-y-1.5 text-xs text-ink">
              <p className="flex items-start gap-2">
                <MapPin className="w-3.5 h-3.5 text-civic-800 shrink-0 mt-0.5" />
                <span>{o.address}</span>
              </p>
              <p className="flex items-center gap-2">
                <Phone className="w-3.5 h-3.5 text-civic-800 shrink-0" />
                <span className="font-mono font-semibold">{o.phone}</span>
              </p>
              <p className="flex items-center gap-2">
                <Mail className="w-3.5 h-3.5 text-civic-800 shrink-0" />
                <span className="font-mono text-civic-800">{o.email}</span>
              </p>
              <p className="flex items-center gap-2 text-muted">
                <Clock className="w-3.5 h-3.5 shrink-0" />
                <span>{o.hours}</span>
              </p>
            </div>
          </div>
        ))}
      </div>

      {/* Citizen Grievance & RTI Notice */}
      <div className="gov-card-warm p-5 flex items-start gap-3 text-xs text-ink">
        <ShieldAlert className="w-5 h-5 text-amber-700 shrink-0 mt-0.5" />
        <div className="space-y-1">
          <p className="font-bold text-civic-900">
            Citizen Grievance Redressal &amp; Right to Information (RTI Act, 2005)
          </p>
          <p className="text-muted leading-relaxed">
            Citizens facing delays beyond the statutory 21-day single-window timeline under the Telangana Municipalities
            Act, 2019 may register a Prajavani / CPGRAMS grievance quoting their application reference ID, or approach
            the Public Information Officer (PIO) of the respective Municipal Corporation / Urban Development Authority.
          </p>
        </div>
      </div>
    </div>
  );
};
