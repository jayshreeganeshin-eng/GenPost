import { io, Socket } from 'socket.io-client';

const WS_URL = process.env.NEXT_PUBLIC_WS_URL || 'ws://localhost:8000';

export class WebSocketService {
  private socket: Socket | null = null;
  private listeners: Map<string, Set<(data: any) => void>> = new Map();
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 5;
  private reconnectDelay = 1000;

  connect(userId?: string) {
    if (this.socket?.connected) return;

    const url = `${WS_URL}/ws/notifications${userId ? `?user_id=${userId}` : ''}`;
    
    this.socket = io(WS_URL, {
      transports: ['websocket', 'polling'],
      reconnection: true,
      reconnectionAttempts: this.maxReconnectAttempts,
      reconnectionDelay: this.reconnectDelay,
    });

    this.socket.on('connect', () => {
      console.log('[WebSocket] Connected');
      this.reconnectAttempts = 0;
      this.emit('connected', { timestamp: new Date().toISOString() });
    });

    this.socket.on('disconnect', (reason) => {
      console.log('[WebSocket] Disconnected:', reason);
      this.emit('disconnected', { reason });
    });

    this.socket.on('message', (data) => {
      this.emit('message', data);
    });

    this.socket.on('notification', (data) => {
      this.emit('notification', data);
    });

    this.socket.on('post_status', (data) => {
      this.emit('post_status', data);
    });

    this.socket.on('error', (error) => {
      console.error('[WebSocket] Error:', error);
      this.emit('error', error);
    });
  }

  disconnect() {
    if (this.socket) {
      this.socket.disconnect();
      this.socket = null;
    }
  }

  on(event: string, callback: (data: any) => void) {
    if (!this.listeners.has(event)) {
      this.listeners.set(event, new Set());
    }
    this.listeners.get(event)!.add(callback);
  }

  off(event: string, callback: (data: any) => void) {
    this.listeners.get(event)?.delete(callback);
  }

  private emit(event: string, data: any) {
    this.listeners.get(event)?.forEach((callback) => {
      try {
        callback(data);
      } catch (error) {
        console.error(`[WebSocket] Error in listener for ${event}:`, error);
      }
    });
  }

  send(event: string, data: any) {
    if (this.socket?.connected) {
      this.socket.emit(event, data);
    } else {
      console.warn('[WebSocket] Not connected, cannot send:', event);
    }
  }

  isConnected(): boolean {
    return this.socket?.connected ?? false;
  }
}

// Live editing collaboration
export class LiveEditService {
  private socket: Socket | null = null;
  private documentId: string | null = null;

  joinDocument(documentId: string, userId: string) {
    this.documentId = documentId;
    
    this.socket = io(`${WS_URL}/ws/live-edit`, {
      transports: ['websocket'],
      query: { documentId, userId },
    });

    this.socket.on('connect', () => {
      console.log('[LiveEdit] Joined document:', documentId);
    });

    this.socket.on('document_update', (data) => {
      // Broadcast to local listeners
      window.dispatchEvent(new CustomEvent('live-edit-update', { detail: data }));
    });

    return this.socket;
  }

  sendUpdate(changes: any) {
    if (this.socket?.connected && this.documentId) {
      this.socket.emit('update', {
        documentId: this.documentId,
        changes,
        timestamp: Date.now(),
      });
    }
  }

  leaveDocument() {
    if (this.socket) {
      this.socket.disconnect();
      this.socket = null;
      this.documentId = null;
    }
  }
}

export const wsService = new WebSocketService();
export const liveEditService = new LiveEditService();
