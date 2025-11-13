import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { HeartPulse, Users, Award, Clock, Star, ArrowRight, CheckCircle2 } from "lucide-react";
import heroImage from "@/assets/hero-bg.jpg";

const Index = () => {
  const services = [
    {
      icon: <HeartPulse className="w-12 h-12 text-primary" />,
      title: "Manual Therapy",
      description: "Expert hands-on treatment for muscle and joint pain relief",
    },
    {
      icon: <Users className="w-12 h-12 text-primary" />,
      title: "Sports Physiotherapy",
      description: "Specialized rehabilitation for athletes and sports injuries",
    },
    {
      icon: <Award className="w-12 h-12 text-primary" />,
      title: "Massage Therapy",
      description: "Therapeutic massage for relaxation and circulation",
    },
    {
      icon: <Clock className="w-12 h-12 text-primary" />,
      title: "Post-Operative Care",
      description: "Comprehensive rehabilitation after surgery",
    },
  ];

  const testimonials = [
    {
      name: "Ali M.",
      text: "After just three sessions, I could walk without pain again! Dr. Arif is truly exceptional.",
      rating: 5,
    },
    {
      name: "Sara K.",
      text: "Very professional and friendly. Highly recommended for anyone seeking quality physiotherapy.",
      rating: 5,
    },
    {
      name: "Hassan R.",
      text: "The best physiotherapy experience I've had. The care and attention to detail are outstanding.",
      rating: 5,
    },
  ];

  const benefits = [
    "Over 10 years of experience",
    "Personalized treatment plans",
    "Modern equipment & techniques",
    "Home visit services available",
    "No referral needed",
    "Flexible appointment scheduling",
  ];

  return (
    <main>
      {/* Hero Section */}
      <section className="relative min-h-[90vh] flex items-center justify-center overflow-hidden">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url(${heroImage})` }}
        >
          <div className="absolute inset-0 bg-gradient-to-r from-primary/90 via-primary/80 to-secondary/70"></div>
        </div>
        
        <div className="container mx-auto container-padding relative z-10">
          <div className="max-w-3xl text-white">
            <h1 className="text-5xl md:text-7xl font-bold mb-6 animate-fade-in text-white">
              Your Movement Is Our Mission
            </h1>
            <p className="text-xl md:text-2xl mb-8 text-white/95 animate-fade-in">
              At PhysioCare Mardan, we help you relieve pain, regain mobility, and live an active, healthy life.
            </p>
            <div className="flex flex-wrap gap-4 animate-fade-in">
              <Link to="/contact">
                <Button size="lg" className="bg-white text-primary hover:bg-white/90 text-lg px-8 py-6 shadow-xl">
                  Book an Appointment
                  <ArrowRight className="ml-2 w-5 h-5" />
                </Button>
              </Link>
              <Link to="/services">
                <Button size="lg" variant="outline" className="border-2 border-white text-white hover:bg-white hover:text-primary text-lg px-8 py-6">
                  Our Services
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Services Overview */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4">Our Services</h2>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              Comprehensive physiotherapy solutions tailored to your needs
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {services.map((service, index) => (
              <Card key={index} className="hover-lift card-shadow border-none">
                <CardContent className="p-6 text-center">
                  <div className="flex justify-center mb-4">{service.icon}</div>
                  <h3 className="text-xl font-semibold mb-3">{service.title}</h3>
                  <p className="text-muted-foreground">{service.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>
          
          <div className="text-center mt-12">
            <Link to="/services">
              <Button size="lg" className="medical-gradient">
                View All Services
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Our Approach */}
      <section className="section-padding bg-medical-light">
        <div className="container mx-auto container-padding">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <h2 className="text-4xl md:text-5xl font-bold mb-6">Our Patient-Centered Approach</h2>
              <p className="text-lg text-muted-foreground mb-6">
                At PhysioCare Mardan, we believe in treating the whole person, not just the symptoms. 
                Our holistic approach combines evidence-based treatments with personalized care to ensure 
                the best possible outcomes for our patients.
              </p>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-8">
                {benefits.map((benefit, index) => (
                  <div key={index} className="flex items-center gap-2">
                    <CheckCircle2 className="w-5 h-5 text-primary flex-shrink-0" />
                    <span className="text-foreground">{benefit}</span>
                  </div>
                ))}
              </div>
              <Link to="/about">
                <Button size="lg" variant="outline" className="border-2">
                  Learn More About Us
                </Button>
              </Link>
            </div>
            <div className="grid grid-cols-2 gap-6">
              <Card className="card-shadow">
                <CardContent className="p-6 text-center">
                  <div className="text-4xl font-bold text-primary mb-2">10+</div>
                  <div className="text-muted-foreground">Years Experience</div>
                </CardContent>
              </Card>
              <Card className="card-shadow">
                <CardContent className="p-6 text-center">
                  <div className="text-4xl font-bold text-primary mb-2">1000+</div>
                  <div className="text-muted-foreground">Happy Patients</div>
                </CardContent>
              </Card>
              <Card className="card-shadow">
                <CardContent className="p-6 text-center">
                  <div className="text-4xl font-bold text-primary mb-2">5</div>
                  <div className="text-muted-foreground">Specializations</div>
                </CardContent>
              </Card>
              <Card className="card-shadow">
                <CardContent className="p-6 text-center">
                  <div className="text-4xl font-bold text-primary mb-2">100%</div>
                  <div className="text-muted-foreground">Dedication</div>
                </CardContent>
              </Card>
            </div>
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="section-padding bg-background">
        <div className="container mx-auto container-padding">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold mb-4">What Our Patients Say</h2>
            <p className="text-xl text-muted-foreground">Real experiences from real people</p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {testimonials.map((testimonial, index) => (
              <Card key={index} className="hover-lift card-shadow border-none bg-gradient-to-br from-white to-medical-light">
                <CardContent className="p-8">
                  <div className="flex gap-1 mb-4">
                    {[...Array(testimonial.rating)].map((_, i) => (
                      <Star key={i} className="w-5 h-5 fill-yellow-400 text-yellow-400" />
                    ))}
                  </div>
                  <p className="text-foreground mb-4 italic">"{testimonial.text}"</p>
                  <p className="font-semibold text-primary">— {testimonial.name}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-padding medical-gradient text-white">
        <div className="container mx-auto container-padding text-center">
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-white">Ready to Start Your Recovery Journey?</h2>
          <p className="text-xl mb-8 text-white/95 max-w-2xl mx-auto">
            Book your appointment today and take the first step towards a pain-free, active life.
          </p>
          <div className="flex flex-wrap gap-4 justify-center">
            <Link to="/contact">
              <Button size="lg" className="bg-white text-primary hover:bg-white/90 text-lg px-8 py-6">
                Book Appointment
              </Button>
            </Link>
            <a href="tel:+923334567890">
              <Button size="lg" variant="outline" className="border-2 border-white text-white hover:bg-white hover:text-primary text-lg px-8 py-6">
                Call Us Now
              </Button>
            </a>
          </div>
        </div>
      </section>

      {/* Structured Data for SEO */}
      <script type="application/ld+json">
        {JSON.stringify({
          "@context": "https://schema.org",
          "@type": "LocalBusiness",
          "name": "PhysioCare Mardan",
          "image": heroImage,
          "@id": "",
          "url": "",
          "telephone": "+92 333 456 7890",
          "address": {
            "@type": "PostalAddress",
            "streetAddress": "Hauptstraße 12",
            "addressLocality": "Mardan",
            "postalCode": "23200",
            "addressCountry": "PK"
          },
          "openingHoursSpecification": [
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
              "opens": "08:00",
              "closes": "18:00"
            },
            {
              "@type": "OpeningHoursSpecification",
              "dayOfWeek": "Saturday",
              "opens": "09:00",
              "closes": "13:00"
            }
          ],
          "priceRange": "$$"
        })}
      </script>
    </main>
  );
};

export default Index;
