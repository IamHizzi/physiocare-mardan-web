import { Card, CardContent } from "@/components/ui/card";

const Terms = () => {
  return (
    <main>
      {/* Page Header */}
      <section className="medical-gradient text-white py-20">
        <div className="container mx-auto container-padding">
          <h1 className="text-5xl md:text-6xl font-bold mb-4 text-white">Terms & Conditions</h1>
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
                  <h2 className="text-2xl font-bold mb-4">Agreement to Terms</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    By accessing or using the services of PhysioCare Mardan, you agree to be bound by these 
                    Terms and Conditions. If you disagree with any part of these terms, please do not use our services.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Services</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    PhysioCare Mardan provides physiotherapy and rehabilitation services including but not limited to:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4 mt-3">
                    <li>Manual therapy and manipulation</li>
                    <li>Sports injury rehabilitation</li>
                    <li>Massage therapy</li>
                    <li>Post-operative rehabilitation</li>
                    <li>Posture and back training</li>
                    <li>Home visit services (within specified radius)</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Appointments and Cancellations</h2>
                  <p className="text-muted-foreground leading-relaxed mb-3">
                    <strong>Scheduling:</strong> Appointments can be scheduled by phone, email, WhatsApp, or through 
                    our website contact form.
                  </p>
                  <p className="text-muted-foreground leading-relaxed mb-3">
                    <strong>Cancellations:</strong> We request at least 24 hours' notice for appointment cancellations 
                    or rescheduling. Late cancellations may be subject to a cancellation fee.
                  </p>
                  <p className="text-muted-foreground leading-relaxed">
                    <strong>No-Show Policy:</strong> Patients who miss their scheduled appointment without prior notice 
                    may be charged a no-show fee.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Payment Terms</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    Payment for services is due at the time of treatment unless other arrangements have been made in 
                    advance. We accept cash and major credit/debit cards. Insurance coverage and billing questions should 
                    be directed to our administrative staff.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Medical Information</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    Patients are responsible for providing accurate and complete medical history and information. 
                    You must inform us of any changes to your health status, medications, or medical conditions that 
                    may affect your treatment.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Treatment Limitations</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    While we strive to provide the best possible care, physiotherapy outcomes can vary based on 
                    individual factors. We cannot guarantee specific results or cure rates. Treatment plans are 
                    recommendations based on professional assessment and may be adjusted as needed.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Patient Responsibilities</h2>
                  <p className="text-muted-foreground leading-relaxed mb-3">
                    Patients agree to:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4">
                    <li>Follow prescribed treatment plans and home exercise programs</li>
                    <li>Attend scheduled appointments or provide adequate notice of cancellation</li>
                    <li>Communicate any concerns or discomfort during treatment</li>
                    <li>Inform us of any adverse reactions or changes in condition</li>
                    <li>Treat staff and facilities with respect</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Liability and Disclaimer</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    PhysioCare Mardan and its staff shall not be liable for any injuries or complications arising from:
                  </p>
                  <ul className="list-disc list-inside space-y-2 text-muted-foreground ml-4 mt-3">
                    <li>Failure to follow prescribed treatment plans</li>
                    <li>Providing incomplete or inaccurate medical information</li>
                    <li>Engaging in activities contrary to professional advice</li>
                    <li>Pre-existing conditions not disclosed to the therapist</li>
                  </ul>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Confidentiality</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    All patient information and medical records are kept confidential in accordance with applicable 
                    privacy laws and regulations. Information will only be shared with your consent or as required by law.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Emergency Situations</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    PhysioCare Mardan provides rehabilitation and therapeutic services, not emergency medical care. 
                    In case of a medical emergency, please contact emergency services immediately or go to the nearest 
                    emergency room.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Intellectual Property</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    All content on our website, including text, images, logos, and materials, is the property of 
                    PhysioCare Mardan and protected by copyright laws. Unauthorized use or reproduction is prohibited.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Modifications to Terms</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    We reserve the right to modify these Terms and Conditions at any time. Changes will be effective 
                    immediately upon posting on our website. Continued use of our services after changes constitutes 
                    acceptance of the modified terms.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Governing Law</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    These Terms and Conditions are governed by and construed in accordance with the laws of Pakistan. 
                    Any disputes arising from these terms shall be subject to the exclusive jurisdiction of the courts 
                    of Pakistan.
                  </p>
                </div>

                <div>
                  <h2 className="text-2xl font-bold mb-4">Contact Information</h2>
                  <p className="text-muted-foreground leading-relaxed">
                    If you have any questions about these Terms and Conditions, please contact us:
                  </p>
                  <div className="mt-4 space-y-2 text-muted-foreground">
                    <p><strong>PhysioCare Mardan</strong></p>
                    <p>Hauptstraße 12, 23200 Mardan, Pakistan</p>
                    <p>Phone: <a href="tel:+923334567890" className="text-primary hover:underline">+92 333 456 7890</a></p>
                    <p>Email: <a href="mailto:info@physiocare-mardan.com" className="text-primary hover:underline">info@physiocare-mardan.com</a></p>
                  </div>
                </div>

                <div className="pt-6 border-t border-border">
                  <p className="text-muted-foreground text-sm">
                    By using the services of PhysioCare Mardan, you acknowledge that you have read, understood, 
                    and agree to be bound by these Terms and Conditions.
                  </p>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>
    </main>
  );
};

export default Terms;
