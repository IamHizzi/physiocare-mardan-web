import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Link } from "react-router-dom";
import { Award, Heart, Users, Target, ArrowRight } from "lucide-react";
import drArifKhan from "@/assets/dr-arif-khan.jpg";

const About = () => {
  const values = [
    {
      icon: <Heart className="w-10 h-10 text-primary" />,
      title: "Patient-Centered Care",
      description: "Every treatment plan is tailored to your unique needs and goals",
    },
    {
      icon: <Award className="w-10 h-10 text-primary" />,
      title: "Excellence",
      description: "Committed to the highest standards of physiotherapy practice",
    },
    {
      icon: <Users className="w-10 h-10 text-primary" />,
      title: "Holistic Approach",
      description: "Treating the whole person, not just symptoms",
    },
    {
      icon: <Target className="w-10 h-10 text-primary" />,
      title: "Long-term Results",
      description: "Focus on sustainable recovery and prevention",
    },
  ];

  return (
    <main>
      {/* Page Header */}
      <section className="medical-gradient text-white py-20">
        <div className="container mx-auto container-padding">
          <h1 className="text-5xl md:text-6xl font-bold mb-4 text-white">About PhysioCare Mardan</h1>
          <p className="text-xl text-white/95 max-w-3xl">
            Dedicated to helping you achieve optimal health and mobility through expert physiotherapy care
          </p>
        </div>
      </section>

      {/* About Dr. Arif Khan */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div className="order-2 lg:order-1">
              <h2 className="text-4xl font-bold mb-6">Meet Dr. Arif Khan</h2>
              <div className="space-y-4 text-lg text-muted-foreground">
                <p className="text-2xl text-primary font-semibold">
                  BSc Physiotherapist & Specialist in Manual Therapy
                </p>
                <p>
                  "I have been a physiotherapist for over 10 years, helping patients recover from injuries 
                  and surgery. My focus is on holistic treatment and long-term recovery, ensuring that each 
                  patient receives personalized care that addresses their unique needs."
                </p>
                <p>
                  Throughout my career, I've had the privilege of helping thousands of patients regain their 
                  mobility and quality of life. From athletes recovering from sports injuries to elderly 
                  patients improving their daily function, I take pride in making a real difference in 
                  people's lives.
                </p>
                <p>
                  My approach combines evidence-based treatments with compassionate care, always listening 
                  to my patients and involving them in their recovery journey. I believe that education and 
                  empowerment are key to successful rehabilitation.
                </p>
              </div>
              <div className="flex flex-wrap gap-4 mt-8">
                <Link to="/contact">
                  <Button size="lg" className="medical-gradient">
                    Book an Appointment
                    <ArrowRight className="ml-2 w-5 h-5" />
                  </Button>
                </Link>
                <Link to="/services">
                  <Button size="lg" variant="outline">
                    View Services
                  </Button>
                </Link>
              </div>
            </div>
            <div className="order-1 lg:order-2">
              <img
                src={drArifKhan}
                alt="Dr. Arif Khan - Physiotherapist"
                className="rounded-2xl shadow-2xl w-full h-auto"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Our Values */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4">Our Core Values</h2>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              The principles that guide our practice every day
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {values.map((value, index) => (
              <Card key={index} className="hover-lift card-shadow border-none">
                <CardContent className="p-6 text-center">
                  <div className="flex justify-center mb-4">{value.icon}</div>
                  <h3 className="text-xl font-semibold mb-3">{value.title}</h3>
                  <p className="text-muted-foreground">{value.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Mission Section */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="max-w-4xl mx-auto">
            <Card className="border-none medical-shadow">
              <CardContent className="p-12">
                <h2 className="text-3xl font-bold mb-6 text-center">Our Mission</h2>
                <p className="text-lg text-muted-foreground text-center leading-relaxed">
                  To provide exceptional physiotherapy services that empower individuals to achieve their 
                  optimal physical function and well-being. We are committed to delivering personalized, 
                  evidence-based care in a compassionate environment, helping our patients move better, 
                  feel better, and live better.
                </p>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* Why Choose Us */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4">Why Choose PhysioCare Mardan?</h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 max-w-5xl mx-auto">
            {[
              "Over 10 years of professional experience",
              "Specialized in manual therapy techniques",
              "Personalized treatment plans for each patient",
              "Modern equipment and evidence-based methods",
              "Home visit services within 10km radius",
              "No doctor's referral required",
              "Flexible appointment scheduling",
              "Comprehensive post-operative rehabilitation",
              "Sports injury specialists",
            ].map((item, index) => (
              <div key={index} className="flex items-start gap-3">
                <div className="w-6 h-6 rounded-full bg-primary flex items-center justify-center flex-shrink-0 mt-1">
                  <span className="text-white text-sm">✓</span>
                </div>
                <p className="text-foreground">{item}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-padding medical-gradient text-white">
        <div className="container mx-auto container-padding text-center">
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-white">Ready to Begin Your Recovery?</h2>
          <p className="text-xl mb-8 text-white/95 max-w-2xl mx-auto">
            Join hundreds of satisfied patients who have regained their mobility and quality of life
          </p>
          <Link to="/contact">
            <Button size="lg" className="bg-white text-primary hover:bg-white/90 text-lg px-8 py-6">
              Schedule Your Consultation
              <ArrowRight className="ml-2 w-5 h-5" />
            </Button>
          </Link>
        </div>
      </section>
    </main>
  );
};

export default About;
