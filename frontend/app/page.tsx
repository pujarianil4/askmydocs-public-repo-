import Hero from "@/components/landing/Hero";
import TechBar from "@/components/landing/TechBar";
import BentoFeatures from "@/components/landing/BentoFeatures";
import HowItWorks from "@/components/landing/HowItWorks";
import EmbedSpotlight from "@/components/landing/EmbedSpotlight";
import ShareSpotlight from "@/components/landing/ShareSpotlight";
import UseCases from "@/components/landing/UseCases";
import FinalCTA from "@/components/landing/FinalCTA";
import LandingFooter from "@/components/landing/LandingFooter";

export default function Home() {
  return (
    <main>
      <Hero />
      <TechBar />
      <BentoFeatures />
      <HowItWorks />
      <EmbedSpotlight />
      <ShareSpotlight />
      <UseCases />
      <FinalCTA />
      <LandingFooter />
    </main>
  );
}
