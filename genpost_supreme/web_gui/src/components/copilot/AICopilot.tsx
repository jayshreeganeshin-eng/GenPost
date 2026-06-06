'use client';

import React, { useState, useCallback, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Sparkles, X, Send, Loader2 } from 'lucide-react';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

interface AICopilotProps {
  context?: {
    page?: string;
    selectedPlatform?: string;
    currentContent?: string;
  };
}

export function AICopilot({ context }: AICopilotProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      role: 'assistant',
      content: "Hi! I'm your GenPost AI Copilot. I can help you create content, optimize posts, and automate your workflow. What would you like to do today?",
      timestamp: new Date(),
    },
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  React.useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = useCallback(async () => {
    if (!inputValue.trim() || isLoading) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: inputValue,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Simulate AI response (replace with actual API call)
      await new Promise((resolve) => setTimeout(resolve, 1000));
      
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: generateAIResponse(inputValue, context),
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error getting AI response:', error);
    } finally {
      setIsLoading(false);
    }
  }, [inputValue, context, isLoading]);

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const quickActions = [
    { label: 'Generate Post', query: 'Help me create a post about trending topics' },
    { label: 'Optimize Content', query: 'How can I improve this content for better engagement?' },
    { label: 'Schedule Tips', query: 'What\'s the best time to post on social media?' },
    { label: 'Platform Advice', query: `Give me tips for ${context?.selectedPlatform || 'social media'}` },
  ];

  return (
    <>
      {/* Floating Button */}
      <motion.button
        className="fixed bottom-6 right-6 z-50 p-4 bg-gradient-to-r from-primary to-accent text-white rounded-full shadow-lg glow-primary hover:shadow-xl transition-all"
        onClick={() => setIsOpen(!isOpen)}
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        initial={{ scale: 0 }}
        animate={{ scale: 1 }}
      >
        {isOpen ? <X size={24} /> : <Sparkles size={24} />}
      </motion.button>

      {/* Chat Panel */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            className="fixed bottom-24 right-6 z-50 w-96 h-[600px] bg-white dark:bg-dark-surface rounded-2xl shadow-2xl border border-gray-200 dark:border-dark-border flex flex-col overflow-hidden"
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 20, scale: 0.95 }}
            transition={{ type: 'spring', damping: 25, stiffness: 300 }}
          >
            {/* Header */}
            <div className="p-4 bg-gradient-to-r from-primary to-accent text-white">
              <div className="flex items-center justify-between">
                <div>
                  <h3 className="font-semibold text-lg">AI Copilot</h3>
                  <p className="text-sm opacity-80">Your intelligent assistant</p>
                </div>
                <button
                  onClick={() => setIsOpen(false)}
                  className="p-1 hover:bg-white/20 rounded-full transition-colors"
                >
                  <X size={20} />
                </button>
              </div>
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4 scrollbar-thin">
              {messages.map((message) => (
                <motion.div
                  key={message.id}
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <div
                    className={`max-w-[80%] p-3 rounded-2xl ${
                      message.role === 'user'
                        ? 'bg-primary text-white rounded-br-md'
                        : 'bg-gray-100 dark:bg-dark-border rounded-bl-md'
                    }`}
                  >
                    <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                    <p className="text-xs mt-1 opacity-60">
                      {message.timestamp.toLocaleTimeString()}
                    </p>
                  </div>
                </motion.div>
              ))}
              {isLoading && (
                <motion.div
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="flex justify-start"
                >
                  <div className="bg-gray-100 dark:bg-dark-border p-3 rounded-2xl rounded-bl-md">
                    <Loader2 className="animate-spin" size={20} />
                  </div>
                </motion.div>
              )}
              <div ref={messagesEndRef} />
            </div>

            {/* Quick Actions */}
            <div className="px-4 py-2 border-t border-gray-200 dark:border-dark-border">
              <div className="flex gap-2 overflow-x-auto pb-2 scrollbar-thin">
                {quickActions.map((action, index) => (
                  <button
                    key={index}
                    onClick={() => setInputValue(action.query)}
                    className="px-3 py-1.5 text-xs bg-gray-100 dark:bg-dark-border hover:bg-primary/10 dark:hover:bg-primary/20 rounded-full whitespace-nowrap transition-colors"
                  >
                    {action.label}
                  </button>
                ))}
              </div>
            </div>

            {/* Input */}
            <div className="p-4 border-t border-gray-200 dark:border-dark-border">
              <div className="flex gap-2">
                <textarea
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Ask me anything..."
                  className="flex-1 resize-none bg-gray-100 dark:bg-dark-border rounded-xl px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-primary max-h-24"
                  rows={1}
                />
                <button
                  onClick={handleSendMessage}
                  disabled={!inputValue.trim() || isLoading}
                  className="p-2 bg-primary text-white rounded-xl hover:bg-primary/90 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                >
                  <Send size={20} />
                </button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}

function generateAIResponse(query: string, context?: AICopilotProps['context']): string {
  const lowerQuery = query.toLowerCase();
  
  if (lowerQuery.includes('generate') || lowerQuery.includes('create')) {
    return `I'd be happy to help you create content! Based on your context${context?.selectedPlatform ? ` for ${context.selectedPlatform}` : ''}, here's what I suggest:\n\n1. Start with a compelling hook\n2. Add value-driven content\n3. Include a clear call-to-action\n4. Use relevant hashtags\n\nWould you like me to generate a complete post for you?`;
  }
  
  if (lowerQuery.includes('optimize') || lowerQuery.includes('improve')) {
    return `Great question! To optimize your content:\n\n• Keep it concise and scannable\n• Use emojis strategically (2-3 max)\n• Ask questions to boost engagement\n• Post at peak times for your audience\n• A/B test different formats\n\nWant me to review specific content?`;
  }
  
  if (lowerQuery.includes('schedule') || lowerQuery.includes('time')) {
    return `Best posting times vary by platform:\n\n📱 Instagram: 11 AM - 1 PM, 7-9 PM\n🐦 Twitter: 12-1 PM, 5-6 PM\n💼 LinkedIn: 8-10 AM, 12 PM\n📘 Facebook: 1-4 PM\n\nI can help you schedule posts at optimal times!`;
  }
  
  return `Thanks for your question! I'm here to help you maximize your social media presence. I can assist with:\n\n✨ Content generation\n📊 Analytics insights\n⏰ Scheduling optimization\n🔄 Automation workflows\n\nWhat would you like to explore?`;
}

export default AICopilot;
