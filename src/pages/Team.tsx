import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Link } from "react-router-dom";
import { Mail, Phone, Award, GraduationCap, Briefcase, Heart, ArrowRight } from "lucide-react";
import drArifKhan from "@/assets/dr-arif-khan.jpg";

const Team = () => {
  const qualifications = [
    {
      icon: <GraduationCap className="w-6 h-6 text-primary" />,
      title: "Education",
      description: "BSc in Physiotherapy",
    },
    {
      icon: <Award className="w-6 h-6 text-primary" />,
      title: "Specialization",
      description: "Manual Therapy Specialist",
    },
    {
      icon: <Briefcase className="w-6 h-6 text-primary" />,
      title: "Experience",
      description: "10+ Years in Practice",
    },
  ];

  const expertise = [
    "Manual Therapy Techniques",
    "Sports Injury Rehabilitation",
    "Post-Operative Care",
    "Chronic Pain Management",
    "Posture Correction",
    "Massage Therapy",
    "Orthopedic Physiotherapy",
    "Geriatric Rehabilitation",
  ];

  return (
    <main>
      {/* Page Header */}
      <section className="medical-gradient text-white py-20">
        <div className="container mx-auto container-padding">
          <h1 className="text-5xl md:text-6xl font-bold mb-4 text-white">Our Team</h1>
          <p className="text-xl text-white/95 max-w-3xl">
            Meet the dedicated professionals committed to your health and recovery
          </p>
        </div>
      </section>

      {/* Main Team Member */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="max-w-6xl mx-auto">
            <Card className="border-none card-shadow overflow-hidden">
              <div className="grid grid-cols-1 lg:grid-cols-5 gap-0">
                <div className="lg:col-span-2">
                  <img
                    src={drArifKhan}
                    alt="Dr. Arif Khan"
                    className="w-full h-full object-cover"
                  />
                </div>
                <CardContent className="lg:col-span-3 p-8 lg:p-12">
                  <div className="mb-6">
                    <h2 className="text-4xl font-bold mb-2">Dr. Arif Khan</h2>
                    <p className="text-2xl text-primary font-semibold mb-4">
                      Physiotherapist & Rehabilitation Expert
                    </p>
                    <div className="flex flex-wrap gap-4 mb-6">
                      <a
                        href="tel:+923334567890"
                        className="flex items-center gap-2 text-muted-foreground hover:text-primary transition-colors"
                      >
                        <Phone className="w-5 h-5" />
                        <span>+92 333 456 7890</span>
                      </a>
                      <a
                        href="mailto:info@physiocare-mardan.com"
                        className="flex items-center gap-2 text-muted-foreground hover:text-primary transition-colors"
                      >
                        <Mail className="w-5 h-5" />
                        <span>info@physiocare-mardan.com</span>
                      </a>
                    </div>
                  </div>

                  <div className="space-y-4 text-muted-foreground mb-8">
                    <p className="leading-relaxed">
                      "I have been a physiotherapist for over 10 years, helping patients recover from 
                      injuries and surgery. My focus is on holistic treatment and long-term recovery, 
                      ensuring that each patient receives personalized care that addresses their unique needs."
                    </p>
                    <p className="leading-relaxed">
                      My passion for physiotherapy stems from the profound impact it has on people's lives. 
                      There's nothing more rewarding than seeing a patient walk pain-free or return to their 
                      favorite activities after treatment.
                    </p>
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
                    {qualifications.map((qual, index) => (
                      <div key={index} className="flex items-center gap-3 p-4 rounded-lg bg-medical-light">
                        {qual.icon}
                        <div>
                          <p className="text-sm text-muted-foreground">{qual.title}</p>
                          <p className="font-semibold text-foreground">{qual.description}</p>
                        </div>
                      </div>
                    ))}
                  </div>

                  <Link to="/contact">
                    <Button size="lg" className="medical-gradient">
                      Book Appointment with Dr. Arif
                      <ArrowRight className="ml-2 w-5 h-5" />
                    </Button>
                  </Link>
                </CardContent>
              </div>
            </Card>
          </div>
        </div>
      </section>

      {/* Areas of Expertise */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="max-w-4xl mx-auto">
            <div className="text-center mb-12">
              <h2 className="text-4xl font-bold mb-4">Areas of Expertise</h2>
              <p className="text-xl text-muted-foreground">
                Specialized skills and knowledge to address your health needs
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {expertise.map((item, index) => (
                <div
                  key={index}
                  className="flex items-center gap-3 p-4 rounded-lg bg-white card-shadow"
                >
                  <div className="w-2 h-2 rounded-full bg-primary flex-shrink-0"></div>
                  <p className="font-medium text-foreground">{item}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* Philosophy Section */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="max-w-4xl mx-auto">
            <Card className="border-none medical-shadow">
              <CardContent className="p-12">
                <div className="flex items-center gap-4 mb-6">
                  <Heart className="w-12 h-12 text-primary" />
                  <h2 className="text-3xl font-bold">Our Treatment Philosophy</h2>
                </div>
                <div className="space-y-4 text-lg text-muted-foreground">
                  <p>
                    At PhysioCare Mardan, we believe that every patient deserves individualized attention 
                    and a treatment plan tailored to their specific needs. We don't believe in one-size-fits-all 
                    solutions.
                  </p>
                  <p>
                    Our approach combines evidence-based techniques with compassionate care. We take the time 
                    to listen to your concerns, understand your goals, and work collaboratively with you 
                    throughout your recovery journey.
                  </p>
                  <p>
                    Education is a crucial part of our treatment process. We empower our patients with knowledge 
                    about their conditions and teach them self-management strategies to prevent future issues 
                    and maintain long-term health.
                  </p>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-padding medical-gradient text-white">
        <div className="container mx-auto container-padding text-center">
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-white">Experience Expert Care</h2>
          <p className="text-xl mb-8 text-white/95 max-w-2xl mx-auto">
            Join the many patients who have benefited from Dr. Arif Khan's expertise and compassionate care
          </p>
          <div className="flex flex-wrap gap-4 justify-center">
            <Link to="/contact">
              <Button size="lg" className="bg-white text-primary hover:bg-white/90 text-lg px-8 py-6">
                Schedule Consultation
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
            <Link to="/services">
              <Button size="lg" variant="outline" className="border-2 border-white text-white hover:bg-white hover:text-primary text-lg px-8 py-6">
                View Our Services
              </Button>
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
};

export default Team;
