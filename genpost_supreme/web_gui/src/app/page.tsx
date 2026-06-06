'use client';

import { motion } from 'framer-motion';
import { Sparkles, Zap, Shield, Globe, Users, Rocket } from 'lucide-react';
import { AICopilot } from '../components/copilot/AICopilot';
import { VisualWorkflowBuilder } from '../components/workflow/VisualWorkflowBuilder';

export default function Home() {
  const features = [
    { icon: Zap, title: 'Absolute Freedom', desc: 'Zero restrictions, zero limits, no paywalls' },
    { icon: Shield, title: 'User Sovereignty', desc: 'You own your data and content' },
    { icon: Globe, title: 'Open Everything', desc: 'Fully open-source with open API' },
    { icon: Users, title: 'Community Powered', desc: 'Built by users, for users' },
  ];

  return (
    <main className="min-h-screen bg-gradient-to-br from-background via-gray-50 to-accent/5 dark:from-dark-bg dark:via-dark-surface dark:to-accent/10">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="text-center"
        >
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
            className="inline-flex items-center gap-2 mb-6 px-4 py-2 bg-primary/10 rounded-full"
          >
            <Sparkles className="text-primary" size={20} />
            <span className="text-sm font-medium text-primary">Free to Free, Online to Online, Generate to Post!</span>
          </motion.div>
          
          <h1 className="text-6xl md:text-7xl font-bold mb-6 gradient-text">
            GenPost Supreme
          </h1>
          <p className="text-xl md:text-2xl text-muted-foreground max-w-3xl mx-auto mb-8">
            The ultimate FREE, open-source social media automation ecosystem granting you god-tier control over your digital presence.
          </p>
          
          <div className="flex flex-wrap justify-center gap-4">
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="px-8 py-4 bg-gradient-to-r from-primary to-accent text-white font-semibold rounded-xl shadow-lg glow-primary hover:shadow-xl transition-all"
            >
              Get Started Free
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="px-8 py-4 bg-white dark:bg-dark-surface border-2 border-primary text-primary font-semibold rounded-xl hover:bg-primary/5 transition-colors"
            >
              View Documentation
            </motion.button>
          </div>
        </motion.div>
      </section>

      {/* Features Grid */}
      <section className="container mx-auto px-4 py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {features.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              whileHover={{ y: -5 }}
              className="p-6 bg-white dark:bg-dark-surface rounded-2xl border border-gray-200 dark:border-dark-border shadow-sm hover:shadow-lg transition-all"
            >
              <feature.icon className="w-12 h-12 text-primary mb-4" />
              <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
              <p className="text-muted-foreground">{feature.desc}</p>
            </motion.div>
          ))}
        </div>
      </section>

      {/* Workflow Builder Demo */}
      <section className="container mx-auto px-4 py-16">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="mb-8"
        >
          <h2 className="text-3xl font-bold mb-4">Visual Automation Builder</h2>
          <p className="text-muted-foreground">Drag-and-drop workflow designer for powerful automation</p>
        </motion.div>
        <VisualWorkflowBuilder />
      </section>

      {/* Tiers Section */}
      <section className="container mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-12">Choose Your Plan</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {[
            { name: 'Free & Unlimited', price: '$0', features: ['Unlimited posts', 'All platforms', 'Basic AI', '3 workflows', 'API access'] },
            { name: 'Pay-as-you-go', price: 'Credits', features: ['Premium AI models', 'Advanced generation', 'Priority queue', 'Analytics', 'Plugins'] },
            { name: 'Pro', price: '$29/mo', features: ['Everything unlimited', 'White-label', 'Team collaboration', 'Custom AI training', '24/7 support'] },
          ].map((tier, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: index * 0.1 }}
              className={`p-8 rounded-2xl border-2 ${index === 0 ? 'border-primary bg-primary/5' : 'border-gray-200 dark:border-dark-border bg-white dark:bg-dark-surface'}`}
            >
              <h3 className="text-2xl font-bold mb-2">{tier.name}</h3>
              <div className="text-4xl font-bold text-primary mb-6">{tier.price}</div>
              <ul className="space-y-3 mb-8">
                {tier.features.map((feature, i) => (
                  <li key={i} className="flex items-center gap-2">
                    <Zap className="text-primary" size={16} />
                    <span>{feature}</span>
                  </li>
                ))}
              </ul>
              <button className="w-full py-3 bg-primary text-white rounded-xl hover:bg-primary/90 transition-colors">
                Get Started
              </button>
            </motion.div>
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-gray-200 dark:border-dark-border mt-20 py-12">
        <div className="container mx-auto px-4 text-center text-muted-foreground">
          <p className="mb-4">Built with ❤️ by the community, for the community</p>
          <p>Free to Free, Online to Online, Generate to Post!</p>
        </div>
      </footer>

      {/* AI Copilot */}
      <AICopilot />
    </main>
  );
}
