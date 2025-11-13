import { MessageCircle } from "lucide-react";

const WhatsAppButton = () => {
  const phoneNumber = "923334567890"; // WhatsApp format without + or spaces
  const message = encodeURIComponent("Hello! I would like to schedule an appointment at PhysioCare Mardan.");

  return (
    <a
      href={`https://wa.me/${phoneNumber}?text=${message}`}
      target="_blank"
      rel="noopener noreferrer"
      className="fixed bottom-6 right-6 z-50 w-14 h-14 bg-[#25D366] hover:bg-[#20BD5A] text-white rounded-full shadow-lg flex items-center justify-center transition-all hover:scale-110 animate-bounce"
      aria-label="Chat on WhatsApp"
    >
      <MessageCircle className="w-7 h-7" />
    </a>
  );
};

export default WhatsAppButton;
