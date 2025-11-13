import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Link } from "react-router-dom";
import { Phone, Mail, MessageCircle, ArrowRight } from "lucide-react";

const FAQ = () => {
  const faqs = [
    {
      question: "How long is a typical session?",
      answer: "Sessions usually last between 30 to 60 minutes, depending on the type of treatment and your individual needs. During your first visit, Dr. Arif Khan will assess your condition and recommend the appropriate session duration for optimal results.",
    },
    {
      question: "Do I need a doctor's referral?",
      answer: "No, you don't need a doctor's referral to book an appointment at PhysioCare Mardan. You can come directly to us for an assessment and treatment. However, if you have a referral from your doctor, please bring it along as it can provide valuable information about your condition.",
    },
    {
      question: "Do you offer home visits?",
      answer: "Yes, we do! We provide home visit services within a 10 km radius around Mardan for patients who have difficulty traveling to our clinic. This service is ideal for post-operative patients, elderly individuals, or anyone with mobility challenges. Please contact us to schedule a home visit.",
    },
    {
      question: "Can I book an appointment online?",
      answer: "Yes, you can easily book an appointment through our contact form on the website. Simply fill out your details and preferred time, and we'll get back to you to confirm your appointment. You can also call us directly or message us on WhatsApp for immediate booking.",
    },
    {
      question: "What should I bring to my first appointment?",
      answer: "Please bring any relevant medical records, imaging results (X-rays, MRI scans), a list of current medications, and comfortable clothing that allows easy access to the area being treated. If you have health insurance, bring your insurance card as well.",
    },
    {
      question: "How many sessions will I need?",
      answer: "The number of sessions varies depending on your condition, its severity, and your individual response to treatment. After your initial assessment, Dr. Arif Khan will create a personalized treatment plan and give you an estimate of the expected duration. Most patients see significant improvement within 3-6 sessions.",
    },
    {
      question: "What payment methods do you accept?",
      answer: "We accept cash payments and most major credit/debit cards. For specific questions about insurance coverage or payment plans, please contact us directly.",
    },
    {
      question: "What conditions do you treat?",
      answer: "We treat a wide range of conditions including back pain, neck pain, sports injuries, post-operative rehabilitation, arthritis, sciatica, shoulder problems, knee issues, and more. We also specialize in posture correction and preventive care.",
    },
    {
      question: "Is physiotherapy painful?",
      answer: "While some treatments may cause mild discomfort, especially when working on injured or tight areas, physiotherapy should not be extremely painful. Dr. Arif Khan will always work within your comfort level and adjust treatments as needed. Many patients actually feel relief during and after sessions.",
    },
    {
      question: "What are your operating hours?",
      answer: "We are open Monday through Friday from 08:00 to 18:00, and Saturdays from 09:00 to 13:00. We are closed on Sundays. We also offer flexible appointment times to accommodate your schedule.",
    },
  ];

  return (
    <main>
      {/* Page Header */}
      <section className="medical-gradient text-white py-20">
        <div className="container mx-auto container-padding">
          <h1 className="text-5xl md:text-6xl font-bold mb-4 text-white">Frequently Asked Questions</h1>
          <p className="text-xl text-white/95 max-w-3xl">
            Find answers to common questions about our physiotherapy services
          </p>
        </div>
      </section>

      {/* FAQ Section */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="max-w-4xl mx-auto">
            <Accordion type="single" collapsible className="space-y-4">
              {faqs.map((faq, index) => (
                <AccordionItem
                  key={index}
                  value={`item-${index}`}
                  className="border border-border rounded-lg px-6 bg-card"
                >
                  <AccordionTrigger className="text-left hover:no-underline">
                    <span className="text-lg font-semibold">{faq.question}</span>
                  </AccordionTrigger>
                  <AccordionContent>
                    <p className="text-muted-foreground leading-relaxed">{faq.answer}</p>
                  </AccordionContent>
                </AccordionItem>
              ))}
            </Accordion>
          </div>
        </div>
      </section>

      {/* Still Have Questions Section */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="max-w-4xl mx-auto">
            <Card className="border-none card-shadow">
              <CardContent className="p-12 text-center">
                <h2 className="text-3xl font-bold mb-4">Still Have Questions?</h2>
                <p className="text-lg text-muted-foreground mb-8">
                  We're here to help! Feel free to reach out to us through any of these channels
                </p>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                  <a
                    href="tel:+923334567890"
                    className="flex flex-col items-center gap-3 p-6 rounded-lg bg-medical-light hover:bg-primary hover:text-white transition-all group"
                  >
                    <Phone className="w-8 h-8 text-primary group-hover:text-white" />
                    <div>
                      <p className="font-semibold">Call Us</p>
                      <p className="text-sm">+92 333 456 7890</p>
                    </div>
                  </a>
                  <a
                    href="mailto:info@physiocare-mardan.com"
                    className="flex flex-col items-center gap-3 p-6 rounded-lg bg-medical-light hover:bg-primary hover:text-white transition-all group"
                  >
                    <Mail className="w-8 h-8 text-primary group-hover:text-white" />
                    <div>
                      <p className="font-semibold">Email Us</p>
                      <p className="text-sm">info@physiocare-mardan.com</p>
                    </div>
                  </a>
                  <a
                    href="https://wa.me/923334567890"
                    target="_blank"
                    rel="noopener noreferrer"
                    className="flex flex-col items-center gap-3 p-6 rounded-lg bg-medical-light hover:bg-primary hover:text-white transition-all group"
                  >
                    <MessageCircle className="w-8 h-8 text-primary group-hover:text-white" />
                    <div>
                      <p className="font-semibold">WhatsApp</p>
                      <p className="text-sm">Chat with us</p>
                    </div>
                  </a>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-padding medical-gradient text-white">
        <div className="container mx-auto container-padding text-center">
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-white">Ready to Get Started?</h2>
          <p className="text-xl mb-8 text-white/95 max-w-2xl mx-auto">
            Book your appointment today and take the first step towards better health
          </p>
          <Link to="/contact">
            <Button size="lg" className="bg-white text-primary hover:bg-white/90 text-lg px-8 py-6">
              Book Appointment
              <ArrowRight className="ml-2 w-5 h-5" />
            </Button>
          </Link>
        </div>
      </section>
    </main>
  );
};

export default FAQ;
