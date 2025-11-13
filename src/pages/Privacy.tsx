import { Card, CardContent } from "@/components/ui/card";

const Privacy = () => {
  return (
    <main>
      {/* Page Header */}
      <section className="medical-gradient text-white py-20">
        <div className="container mx-auto container-padding">
          <h1 className="text-5xl md:text-6xl font-bold mb-4 text-white">Privacy Policy</h1>
          <p className="text-xl text-white/95">Last updated: {new Date().toLocaleDateString()}</p>
        </div>
      </section>

      {/* Content */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="max-w-4xl mx-auto">
            <Card className="border-none card-shadow">
              <CardContent className="p-8 md:p-12 space-y-8">
                <div>
                  <h2 className="text-2xl font-bold mb-4">Introduction</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    At PhysioCare Mardan, we are committed to protecting your privacy and ensuring the security 
                    of your personal information. This Privacy Policy explains how we collect, use, and safeguard 
                    your data when you use our services or visit our website.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Information We Collect</h2>
                  <p className="text-muted-foreground leading-relaxed mb-3">
                    We may collect the following types of information:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4">
                    <li>Personal identification information (name, email address, phone number)</li>
                    <li>Medical history and health information relevant to your treatment</li>
                    <li>Appointment and treatment records</li>
                    <li>Payment and billing information</li>
                    <li>Communication preferences</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">How We Use Your Information</h2>
                  <p className="text-muted-foreground leading-relaxed mb-3">
                    We use your information for the following purposes:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4">
                    <li>To provide and improve our physiotherapy services</li>
                    <li>To schedule and manage appointments</li>
                    <li>To communicate with you about your treatment</li>
                    <li>To process payments and maintain billing records</li>
                    <li>To send appointment reminders and health-related information</li>
                    <li>To comply with legal and regulatory requirements</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Data Security</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    We implement appropriate technical and organizational measures to protect your personal 
                    information against unauthorized access, alteration, disclosure, or destruction. Your medical 
                    records are stored securely and access is restricted to authorized personnel only.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Information Sharing</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    We do not sell, trade, or rent your personal information to third parties. We may share your 
                    information only in the following circumstances:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4 mt-3">
                    <li>With your explicit consent</li>
                    <li>With healthcare professionals involved in your treatment</li>
                    <li>When required by law or legal process</li>
                    <li>To protect our rights, property, or safety, or that of others</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Your Rights</h2>
                  <p className="text-muted-foreground leading-relaxed mb-3">
                    You have the right to:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4">
                    <li>Access your personal and medical information</li>
                    <li>Request corrections to inaccurate information</li>
                    <li>Request deletion of your information (subject to legal requirements)</li>
                    <li>Opt-out of marketing communications</li>
                    <li>Receive a copy of your medical records</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Cookies and Website Data</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    Our website may use cookies and similar technologies to enhance your browsing experience. 
                    You can control cookie settings through your browser preferences.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Children's Privacy</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    Our services may be used by minors under the supervision of parents or guardians. We collect 
                    and process information about minors only with parental consent and in accordance with applicable laws.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Changes to This Policy</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    We may update this Privacy Policy from time to time. We will notify you of any significant 
                    changes by posting the new policy on our website and updating the "Last updated" date.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Contact Us</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    If you have any questions or concerns about this Privacy Policy or our data practices, 
                    please contact us:
                  </p>
                  <div className="mt-4 space-y-2 text-muted-foreground">
                    <p><strong>PhysioCare Mardan</strong></p>
                    <p>Hauptstraße 12, 23200 Mardan, Pakistan</p>
                    <p>Phone: <a href="tel:+923334567890" className="text-primary hover:underline">+92 333 456 7890</a></p>
                    <p>Email: <a href="mailto:info@physiocare-mardan.com" className="text-primary hover:underline">info@physiocare-mardan.com</a></p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>
    </main>
  );
};

export default Privacy;
