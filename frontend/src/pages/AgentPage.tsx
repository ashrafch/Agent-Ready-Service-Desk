import { Button, Grid, JsonInput, NumberInput, Paper, Text, Textarea, TextInput, Title } from '@mantine/core';
import { useForm } from '@mantine/form';
import { useMutation, useQuery } from '@tanstack/react-query';

import { api } from '../api/client';
import { StateView } from '../components/StateView';

export function AgentPage() {
  const manifest = useQuery({ queryKey: ['agent-manifest'], queryFn: api.agentManifest });
  const state = useQuery({ queryKey: ['agent-state'], queryFn: api.agentState });
  const actions = useQuery({ queryKey: ['agent-actions'], queryFn: api.agentActions });
  const form = useForm({
    initialValues: {
      customer_id: 1,
      machine_id: 1,
      title: 'Agent prepared intervention draft',
      raw_notes: 'Observed anomaly, prepared checks and proposed corrective action.',
      estimated_hours: 2,
      technician_name: 'AI Agent',
    },
  });
  const createDraft = useMutation({ mutationFn: api.createAgentDraft });

  return (
    <>
      <div className="pageHeader">
        <div>
          <Title order={2}>Agent Layer</Title>
          <Text c="dimmed">Structured contract, state and safe action test surface.</Text>
        </div>
      </div>
      <Grid>
        <Grid.Col span={{ base: 12, md: 6 }}>
          <StateView
            isLoading={manifest.isLoading || state.isLoading || actions.isLoading}
            error={manifest.error || state.error || actions.error}
          >
            <Paper withBorder p="md" radius="sm">
              <Title order={4}>Manifest</Title>
              <JsonInput value={JSON.stringify(manifest.data, null, 2)} autosize minRows={8} readOnly />
            </Paper>
            <Paper withBorder p="md" radius="sm">
              <Title order={4}>State</Title>
              <JsonInput value={JSON.stringify(state.data, null, 2)} autosize minRows={6} readOnly />
            </Paper>
            <Paper withBorder p="md" radius="sm">
              <Title order={4}>Actions</Title>
              <JsonInput value={JSON.stringify(actions.data, null, 2)} autosize minRows={8} readOnly />
            </Paper>
          </StateView>
        </Grid.Col>
        <Grid.Col span={{ base: 12, md: 6 }}>
          <Paper withBorder p="md" radius="sm">
            <Title order={4}>Create intervention draft</Title>
            <form onSubmit={form.onSubmit((values) => createDraft.mutate(values))}>
              <NumberInput label="Customer ID" min={1} required {...form.getInputProps('customer_id')} />
              <NumberInput label="Machine ID" min={1} mt="sm" {...form.getInputProps('machine_id')} />
              <TextInput label="Title" required mt="sm" {...form.getInputProps('title')} />
              <Textarea label="Raw notes" required mt="sm" minRows={4} {...form.getInputProps('raw_notes')} />
              <NumberInput label="Estimated hours" min={0} mt="sm" {...form.getInputProps('estimated_hours')} />
              <TextInput label="Technician" mt="sm" {...form.getInputProps('technician_name')} />
              <Button type="submit" mt="md" loading={createDraft.isPending}>
                Request approval
              </Button>
            </form>
            {createDraft.data ? (
              <JsonInput mt="md" value={JSON.stringify(createDraft.data, null, 2)} autosize minRows={5} readOnly />
            ) : null}
            {createDraft.error ? (
              <Text c="red" mt="md">
                {createDraft.error.message}
              </Text>
            ) : null}
          </Paper>
        </Grid.Col>
      </Grid>
    </>
  );
}
