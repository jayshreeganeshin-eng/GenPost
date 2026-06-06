'use client';

import React, { useState, useCallback, useRef } from 'react';
import { motion } from 'framer-motion';
import { Plus, Trash2, GripVertical, Play, Pause, Settings } from 'lucide-react';
import {
  ReactFlow,
  Background,
  Controls,
  MiniMap,
  useNodesState,
  useEdgesState,
  addEdge,
  Connection,
  Edge,
  Node,
} from '@xyflow/react';
import '@xyflow/react/dist/style.css';

interface WorkflowNodeData {
  label: string;
  type: 'trigger' | 'action' | 'condition' | 'platform';
  icon?: string;
  config?: Record<string, any>;
}

type WorkflowNode = Node<WorkflowNodeData>;

const initialNodes: WorkflowNode[] = [
  {
    id: '1',
    type: 'custom',
    position: { x: 250, y: 0 },
    data: { label: 'Schedule Trigger', type: 'trigger' },
  },
  {
    id: '2',
    type: 'custom',
    position: { x: 250, y: 150 },
    data: { label: 'Generate Content', type: 'action' },
  },
  {
    id: '3',
    type: 'custom',
    position: { x: 250, y: 300 },
    data: { label: 'Post to Platforms', type: 'platform' },
  },
];

const initialEdges: Edge[] = [
  { id: 'e1-2', source: '1', target: '2', animated: true },
  { id: 'e2-3', source: '2', target: '3', animated: true },
];

const nodeTypes = {
  custom: CustomNode,
};

function CustomNode({ id, data }: { id: string; data: WorkflowNodeData }) {
  const getBgColor = () => {
    switch (data.type) {
      case 'trigger':
        return 'bg-purple-500';
      case 'action':
        return 'bg-blue-500';
      case 'condition':
        return 'bg-orange-500';
      case 'platform':
        return 'bg-green-500';
      default:
        return 'bg-gray-500';
    }
  };

  return (
    <div className={`px-4 py-3 shadow-lg rounded-xl border-2 border-white dark:border-dark-border ${getBgColor()} text-white min-w-[180px]`}>
      <div className="flex items-center gap-2">
        <GripVertical size={16} className="cursor-grab opacity-50" />
        <span className="font-medium text-sm">{data.label}</span>
      </div>
      {data.config && (
        <div className="mt-2 text-xs opacity-80">
          {Object.entries(data.config).slice(0, 2).map(([key, value]) => (
            <div key={key}>{key}: {String(value)}</div>
          ))}
        </div>
      )}
    </div>
  );
}

export function VisualWorkflowBuilder() {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);
  const [isRunning, setIsRunning] = useState(false);

  const onConnect = useCallback(
    (params: Connection) => setEdges((eds) => addEdge(params, eds)),
    [setEdges]
  );

  const addNode = (type: WorkflowNodeData['type']) => {
    const newNode: WorkflowNode = {
      id: `node-${Date.now()}`,
      type: 'custom',
      position: {
        x: Math.random() * 400,
        y: Math.random() * 400,
      },
      data: {
        label: `${type.charAt(0).toUpperCase() + type.slice(1)}`,
        type,
      },
    };
    setNodes((nds) => [...nds, newNode]);
  };

  const deleteSelected = () => {
    setNodes((nds) => nds.filter((node) => !node.selected));
    setEdges((eds) => eds.filter((edge) => !edge.selected));
  };

  const toggleWorkflow = () => {
    setIsRunning(!isRunning);
  };

  return (
    <div className="w-full h-[600px] bg-white dark:bg-dark-surface rounded-2xl border border-gray-200 dark:border-dark-border overflow-hidden">
      {/* Toolbar */}
      <div className="p-4 border-b border-gray-200 dark:border-dark-border flex items-center justify-between">
        <div className="flex items-center gap-2">
          <h3 className="font-semibold text-lg">Visual Workflow Builder</h3>
          <span className={`px-2 py-1 text-xs rounded-full ${isRunning ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'}`}>
            {isRunning ? 'Running' : 'Stopped'}
          </span>
        </div>
        
        <div className="flex items-center gap-2">
          <button
            onClick={() => addNode('trigger')}
            className="px-3 py-1.5 text-sm bg-purple-100 dark:bg-purple-900/30 text-purple-700 dark:text-purple-300 rounded-lg hover:bg-purple-200 dark:hover:bg-purple-900/50 transition-colors"
          >
            <Plus size={16} className="inline mr-1" />
            Trigger
          </button>
          <button
            onClick={() => addNode('action')}
            className="px-3 py-1.5 text-sm bg-blue-100 dark:bg-blue-900/30 text-blue-700 dark:text-blue-300 rounded-lg hover:bg-blue-200 dark:hover:bg-blue-900/50 transition-colors"
          >
            <Plus size={16} className="inline mr-1" />
            Action
          </button>
          <button
            onClick={() => addNode('platform')}
            className="px-3 py-1.5 text-sm bg-green-100 dark:bg-green-900/30 text-green-700 dark:text-green-300 rounded-lg hover:bg-green-200 dark:hover:bg-green-900/50 transition-colors"
          >
            <Plus size={16} className="inline mr-1" />
            Platform
          </button>
          
          <div className="w-px h-6 bg-gray-300 dark:bg-dark-border mx-2" />
          
          <button
            onClick={toggleWorkflow}
            className={`px-3 py-1.5 text-sm rounded-lg transition-colors ${
              isRunning
                ? 'bg-red-100 text-red-700 hover:bg-red-200'
                : 'bg-green-100 text-green-700 hover:bg-green-200'
            }`}
          >
            {isRunning ? <Pause size={16} className="inline mr-1" /> : <Play size={16} className="inline mr-1" />}
            {isRunning ? 'Stop' : 'Run'}
          </button>
          
          <button
            onClick={deleteSelected}
            className="p-2 text-red-600 hover:bg-red-100 rounded-lg transition-colors"
            title="Delete selected"
          >
            <Trash2 size={16} />
          </button>
          
          <button className="p-2 text-gray-600 hover:bg-gray-100 rounded-lg transition-colors">
            <Settings size={16} />
          </button>
        </div>
      </div>

      {/* React Flow Canvas */}
      <div className="h-[calc(600px-73px)]">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          onConnect={onConnect}
          nodeTypes={nodeTypes}
          fitView
          snapToGrid
          snapGrid={[15, 15]}
          className="bg-gray-50 dark:bg-dark-bg"
        >
          <Background color="#888" gap={15} />
          <Controls />
          <MiniMap 
            nodeStrokeColor={(n) => {
              if (n.data?.type === 'trigger') return '#a855f7';
              if (n.data?.type === 'action') return '#3b82f6';
              if (n.data?.type === 'platform') return '#22c55e';
              return '#6b7280';
            }}
            nodeColor={(n) => {
              if (n.data?.type === 'trigger') return '#e9d5ff';
              if (n.data?.type === 'action') return '#dbeafe';
              if (n.data?.type === 'platform') return '#dcfce7';
              return '#f3f4f6';
            }}
            className="bg-white dark:bg-dark-surface border border-gray-200 dark:border-dark-border"
          />
        </ReactFlow>
      </div>
    </div>
  );
}

export default VisualWorkflowBuilder;
