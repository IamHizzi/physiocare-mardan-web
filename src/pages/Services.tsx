import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Link } from "react-router-dom";
import { Hand, Trophy, Sparkles, HeartPulse, Activity, ArrowRight, CheckCircle2 } from "lucide-react";

const Services = () => {
  const services = [
    {
      icon: <Hand className="w-12 h-12 text-primary" />,
      title: "Manual Therapy",
      description: "Specialized hands-on techniques to treat muscle and joint pain",
      benefits: [
        "Relief from chronic pain",
        "Improved joint mobility",
        "Reduced muscle tension",
        "Enhanced range of motion",
      ],
    },
    {
      icon: <Trophy className="w-12 h-12 text-primary" />,
      title: "Sports Physiotherapy",
      description: "Expert rehabilitation for athletes and sports-related injuries",
      benefits: [
        "Faster recovery from injuries",
        "Performance optimization",
        "Injury prevention strategies",
        "Sport-specific rehabilitation",
      ],
    },
    {
      icon: <Sparkles className="w-12 h-12 text-primary" />,
      title: "Massage Therapy",
      description: "Therapeutic massage for relaxation and improved circulation",
      benefits: [
        "Stress and tension relief",
        "Improved blood circulation",
        "Enhanced muscle recovery",
        "Better sleep quality",
      ],
    },
    {
      icon: <HeartPulse className="w-12 h-12 text-primary" />,
      title: "Post-Operative Rehabilitation",
      description: "Comprehensive care following surgical procedures",
      benefits: [
        "Accelerated healing process",
        "Reduced post-surgery complications",
        "Restoration of function",
        "Personalized recovery plans",
      ],
    },
    {
      icon: <Activity className="w-12 h-12 text-primary" />,
      title: "Back and Posture Training",
      description: "Specialized programs to improve posture and alleviate back pain",
      benefits: [
        "Improved posture alignment",
        "Reduced back pain",
        "Core strength development",
        "Preventive care education",
      ],
    },
  ];

  return (
    <main>
      {/* Page Header */}
      <section className="medical-gradient text-white py-20">
        <div className="container mx-auto container-padding">
          <h1 className="text-5xl md:text-6xl font-bold mb-4 text-white">Our Services</h1>
          <p className="text-xl text-white/95 max-w-3xl">
            Comprehensive physiotherapy solutions tailored to your specific needs and recovery goals
          </p>
        </div>
      </section>

      {/* Services Grid */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {services.map((service, index) => (
              <Card key={index} className="hover-lift card-shadow border-none">
                <CardHeader>
                  <div className="flex items-start gap-4">
                    <div className="p-3 rounded-lg bg-medical-light">
                      {service.icon}
                    </div>
                    <div>
                      <CardTitle className="text-2xl mb-2">{service.title}</CardTitle>
                      <p className="text-muted-foreground">{service.description}</p>
                    </div>
                  </div>
                </CardHeader>
                <CardContent>
                  <h4 className="font-semibold mb-3 text-primary">Benefits:</h4>
                  <ul className="space-y-2">
                    {service.benefits.map((benefit, idx) => (
                      <li key={idx} className="flex items-center gap-2">
                        <CheckCircle2 className="w-5 h-5 text-primary flex-shrink-0" />
                        <span className="text-foreground">{benefit}</span>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Treatment Process */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4">Our Treatment Process</h2>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              A systematic approach to ensure the best outcomes for every patient
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            {[
              {
                step: "01",
                title: "Initial Assessment",
                description: "Comprehensive evaluation of your condition and medical history",
              },
              {
                step: "02",
                title: "Treatment Plan",
                description: "Customized plan tailored to your specific needs and goals",
              },
              {
                step: "03",
                title: "Active Treatment",
                description: "Hands-on therapy sessions with progress monitoring",
              },
              {
                step: "04",
                title: "Recovery & Prevention",
                description: "Home exercises and strategies to prevent recurrence",
              },
            ].map((phase, index) => (
              <Card key={index} className="text-center hover-lift card-shadow border-none">
                <CardContent className="p-6">
                  <div className="text-5xl font-bold text-primary mb-4">{phase.step}</div>
                  <h3 className="text-xl font-semibold mb-3">{phase.title}</h3>
                  <p className="text-muted-foreground">{phase.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Common Conditions We Treat */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4">Conditions We Treat</h2>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              Expert care for a wide range of musculoskeletal conditions
            </p>
          </div>

          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 max-w-5xl mx-auto">
            {[
              "Back Pain",
              "Neck Pain",
              "Shoulder Injuries",
              "Knee Problems",
              "Hip Conditions",
              "Sports Injuries",
              "Arthritis",
              "Sciatica",
              "Sprains & Strains",
              "Post-Surgery Rehab",
              "Posture Issues",
              "Work-Related Injuries",
            ].map((condition, index) => (
              <div
                key={index}
                className="p-4 rounded-lg bg-medical-light text-center font-medium hover:bg-primary hover:text-white transition-all cursor-default"
              >
                {condition}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* FAQ Section */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="max-w-3xl mx-auto">
            <h2 className="text-4xl font-bold mb-12 text-center">Service Information</h2>
            <div className="space-y-6">
              <Card className="border-none card-shadow">
                <CardContent className="p-6">
                  <h3 className="font-semibold text-lg mb-2 text-primary">Session Duration</h3>
                  <p className="text-muted-foreground">
                    Typically 30-60 minutes depending on the treatment type and your specific needs
                  </p>
                </CardContent>
              </Card>
              <Card className="border-none card-shadow">
                <CardContent className="p-6">
                  <h3 className="font-semibold text-lg mb-2 text-primary">Home Visits</h3>
                  <p className="text-muted-foreground">
                    Yes, we offer home visits within a 10 km radius around Mardan for patients who cannot travel
                  </p>
                </CardContent>
              </Card>
              <Card className="border-none card-shadow">
                <CardContent className="p-6">
                  <h3 className="font-semibold text-lg mb-2 text-primary">Insurance & Payment</h3>
                  <p className="text-muted-foreground">
                    We accept various payment methods. Please contact us for specific insurance questions
                  </p>
                </CardContent>
              </Card>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-padding medical-gradient text-white">
        <div className="container mx-auto container-padding text-center">
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-white">Ready to Start Your Treatment?</h2>
          <p className="text-xl mb-8 text-white/95 max-w-2xl mx-auto">
            Book your appointment today and begin your journey to recovery
          </p>
          <div className="flex flex-wrap gap-4 justify-center">
            <Link to="/contact">
              <Button size="lg" className="bg-white text-primary hover:bg-white/90 text-lg px-8 py-6">
                Book Appointment
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
            <Link to="/faq">
              <Button size="lg" variant="outline" className="border-2 border-white text-white hover:bg-white hover:text-primary text-lg px-8 py-6">
                View FAQs
              </Button>
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
};

export default Services;
